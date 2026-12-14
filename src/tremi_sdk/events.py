"""Listen for authorized resource invalidations through the Tremi API key."""

from __future__ import annotations

import asyncio
import inspect
import logging
import random
from collections.abc import AsyncIterator, Awaitable, Callable, Iterator
from concurrent.futures import Future
from contextlib import asynccontextmanager, contextmanager, suppress
from dataclasses import dataclass
from threading import RLock, Thread
from urllib.parse import urlsplit, urlunsplit

from pydantic import ValidationError
from websockets.asyncio.client import connect
from websockets.exceptions import ConnectionClosed, InvalidHandshake

from ._environment import TremiConfigurationError, resolve_api_origin
from ._events_protocol import (
  AUTHENTICATE_TYPE,
  AuthenticateFrame,
  ErrorFrame,
  ReadyFrame,
  ResourceChangedFrame,
  server_frame,
)

logger = logging.getLogger(__name__)
# websockets logs complete frames at DEBUG, including the first-frame credential.
_wire_logger = logging.Logger("tremi.events.transport", level=logging.WARNING)
TremiResourceChanged = ResourceChangedFrame
ReadyCallback = Callable[[], object]
TokenSupplier = Callable[[], str | Awaitable[str] | None]
_CLOSE_CODES = {4400: "invalid_message", 4401: "authentication_failed", 4403: "unavailable"}
_TRANSIENT_ERRORS = (InvalidHandshake, OSError, TimeoutError)
_STOP = object()


class TremiEventError(Exception):
  """Report terminal socket errors and local delivery gaps by stable code."""

  def __init__(self, code: str):
    self.code = code
    super().__init__(f"Tremi events connection failed ({code})")


def _socket_url(origin: str) -> str:
  """Select the socket path on the resolved HTTP origin."""
  url = urlsplit(origin)
  scheme = "wss" if url.scheme == "https" else "ws"
  return urlunsplit((scheme, url.netloc, "/ws/api/public/v1/events/", "", ""))


@dataclass(eq=False)
class _Subscriber(AsyncIterator[TremiResourceChanged]):
  """Receive an independent bounded stream from a shared socket."""

  queue: asyncio.Queue
  on_ready: ReadyCallback | None
  ready_task: asyncio.Task | None = None
  stopped: bool = False

  async def __anext__(self) -> TremiResourceChanged:
    item = await self.queue.get()
    if item is _STOP:
      self.queue.put_nowait(_STOP)
      raise StopAsyncIteration
    if isinstance(item, Exception):
      self.queue.put_nowait(_STOP)
      raise item
    return item

  def stop(self, error: Exception | None = None) -> None:
    """Wake a blocked iterator and cancel any pending ready callback."""
    if self.stopped:
      return
    self.stopped = True
    if self.ready_task is not None and self.ready_task is not asyncio.current_task():
      self.ready_task.cancel()
    while not self.queue.empty():
      self.queue.get_nowait()
    self.queue.put_nowait(error if error else _STOP)


class AsyncTremiEvents:
  """Own one lazily opened feed for an asynchronous API client."""

  def __init__(self, get_base_url: Callable[[], str | None], get_token: TokenSupplier):
    self._get_base_url = get_base_url
    self._get_token = get_token
    self._subscriptions: set[_Subscriber] = set()
    self._task: asyncio.Task | None = None
    self._ready = False
    self._failure: TremiEventError | None = None

  @asynccontextmanager
  async def stream(
    self, *, on_ready: ReadyCallback | None = None
  ) -> AsyncIterator[AsyncIterator[TremiResourceChanged]]:
    """Listen until the context exits, sharing the current client's connection."""
    subscriber = self._subscribe(on_ready)
    try:
      yield subscriber
    finally:
      await self._unsubscribe(subscriber)

  def _subscribe(self, on_ready: ReadyCallback | None) -> _Subscriber:
    subscriber = _Subscriber(asyncio.Queue(maxsize=256), on_ready)
    self._subscriptions.add(subscriber)
    if self._failure:
      subscriber.stop(self._failure)
    elif self._ready:
      self._notify_ready(subscriber)
    elif self._task is None:
      self._task = asyncio.create_task(self._run())
    return subscriber

  async def _unsubscribe(self, subscriber: _Subscriber) -> None:
    if subscriber not in self._subscriptions:
      return
    subscriber.stop()
    self._subscriptions.discard(subscriber)
    if not self._subscriptions:
      await self.aclose()

  async def aclose(self) -> None:
    """Cancel connection, retries, and pending reads and allow a fresh context."""
    task, self._task = self._task, None
    self._ready = False
    self._failure = None
    for subscriber in self._subscriptions:
      subscriber.stop()
    self._subscriptions.clear()
    if task is not None:
      task.cancel()
      with suppress(asyncio.CancelledError):
        await task

  def _notify_ready(self, subscriber: _Subscriber) -> None:
    if subscriber.on_ready is None or subscriber.stopped:
      return
    if subscriber.ready_task is not None:
      subscriber.ready_task.cancel()

    async def invoke():
      try:
        result = subscriber.on_ready()
        if inspect.isawaitable(result):
          await result
      except Exception:
        logger.warning("Tremi events ready callback failed")
        subscriber.stop(TremiEventError("ready_callback_failed"))

    subscriber.ready_task = asyncio.create_task(invoke())

  def _deliver(self, frame: TremiResourceChanged) -> None:
    for subscriber in self._subscriptions:
      if subscriber.stopped:
        continue
      try:
        subscriber.queue.put_nowait(frame)
      except asyncio.QueueFull:
        subscriber.stop(TremiEventError("buffer_overflow"))

  async def _run(self) -> None:
    attempt = 0
    while True:
      try:
        base_url = self._get_base_url()
        async with asyncio.timeout(10):
          token = self._get_token()
          if inspect.isawaitable(token):
            token = await token
        if not token:
          raise TremiEventError("authentication_failed")
        try:
          url = _socket_url(resolve_api_origin(token, base_url))
        except TremiConfigurationError:
          raise TremiEventError("invalid_message") from None
        try:
          auth = AuthenticateFrame(type=AUTHENTICATE_TYPE, api_key=token)
        except ValidationError:
          raise TremiEventError("authentication_failed") from None
        async with _NoRedirectConnection(
          url, open_timeout=10, close_timeout=1, max_size=65536, logger=_wire_logger
        ) as socket:
          await socket.send(auth.model_dump_json())
          async with asyncio.timeout(10):
            frame = self._parse(await socket.recv())
          if isinstance(frame, ErrorFrame):
            raise TremiEventError(frame.code)
          if not isinstance(frame, ReadyFrame):
            raise TremiEventError("invalid_message")
          self._ready = True
          attempt = 0
          for subscriber in self._subscriptions:
            self._notify_ready(subscriber)
          while True:
            frame = self._parse(await socket.recv())
            if isinstance(frame, ErrorFrame):
              raise TremiEventError(frame.code)
            if isinstance(frame, ResourceChangedFrame):
              self._deliver(frame)
      except TremiEventError as error:
        self._terminate(error)
        return
      except ConnectionClosed as error:
        code = _CLOSE_CODES.get(error.rcvd.code) if error.rcvd is not None else None
        if code:
          self._terminate(TremiEventError(code))
          return
      except _TRANSIENT_ERRORS:
        pass
      except Exception:
        # Token providers are caller code and may fail with an application exception.
        self._terminate(TremiEventError("unavailable"))
        return
      self._ready = False
      await asyncio.sleep(random.random() * min(30, 0.5 * 2**attempt))
      attempt = min(attempt + 1, 6)

  def _terminate(self, error: TremiEventError) -> None:
    self._ready = False
    self._failure = error
    for subscriber in self._subscriptions:
      subscriber.stop(error)

  @staticmethod
  def _parse(data: str | bytes):
    if isinstance(data, str):
      with suppress(ValidationError):
        return server_frame.validate_json(data)
    return None


class _NoRedirectConnection(connect):
  """Do not present an API key to a redirected WebSocket endpoint."""

  def process_redirect(self, exc: Exception) -> Exception:
    return exc


class _BlockingEvents(Iterator[TremiResourceChanged]):
  """Bridge a blocking caller to a subscription on the client's event loop."""

  def __init__(self, owner, loop, subscriber):
    self._owner = owner
    self._loop = loop
    self._subscriber = subscriber

  def __next__(self) -> TremiResourceChanged:
    # Serialize submission with worker shutdown so a pending read cannot be
    # queued on a loop that is about to stop.
    with self._owner._lock:
      if self._owner._loop is not self._loop:
        raise StopIteration
      future = asyncio.run_coroutine_threadsafe(self._subscriber.__anext__(), self._loop)
    try:
      return future.result()
    except StopAsyncIteration:
      raise StopIteration from None
    except BaseException:
      future.cancel()
      raise


class TremiEvents:
  """Expose blocking iterators backed by one lazily started async worker."""

  def __init__(self, get_base_url: Callable[[], str | None], get_token: TokenSupplier):
    self._feed = AsyncTremiEvents(get_base_url, get_token)
    self._lock = RLock()
    self._loop: asyncio.AbstractEventLoop | None = None
    self._thread: Thread | None = None
    self._subscribers = 0

  @contextmanager
  def stream(
    self, *, on_ready: ReadyCallback | None = None
  ) -> Iterator[Iterator[TremiResourceChanged]]:
    """Share the worker and socket with other contexts on this client."""

    async def invoke():
      if on_ready is not None:
        await asyncio.to_thread(on_ready)

    with self._lock:
      loop = self._ensure_loop()
      context = self._feed.stream(on_ready=invoke if on_ready else None)
      subscriber = self._submit(context.__aenter__(), loop).result()
      self._subscribers += 1
    try:
      yield _BlockingEvents(self, loop, subscriber)
    finally:
      with self._lock:
        if self._loop is loop:
          self._submit(context.__aexit__(None, None, None), loop).result()
          self._subscribers -= 1
          if not self._subscribers:
            self.close()

  def close(self) -> None:
    """Stop the current worker and all of its iterators."""
    with self._lock:
      loop, self._loop = self._loop, None
      thread, self._thread = self._thread, None
      self._subscribers = 0
      if loop is None:
        return
      self._submit(self._feed.aclose(), loop).result()
      loop.call_soon_threadsafe(loop.stop)
      if thread is not None:
        thread.join()

  def _ensure_loop(self) -> asyncio.AbstractEventLoop:
    if self._loop is not None:
      return self._loop
    loop = asyncio.new_event_loop()

    def run() -> None:
      try:
        loop.run_forever()
      finally:
        loop.run_until_complete(loop.shutdown_asyncgens())
        loop.close()

    self._loop = loop
    self._thread = Thread(target=run, name="tremi-events", daemon=True)
    self._thread.start()
    return loop

  @staticmethod
  def _submit(coroutine, loop) -> Future:
    return asyncio.run_coroutine_threadsafe(coroutine, loop)
