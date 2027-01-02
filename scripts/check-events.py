"""Smoke-test the installed sync and async events SDKs against a local socket."""

import asyncio
import json
import logging
from contextlib import suppress
from http import HTTPStatus
from importlib.resources import files
from pathlib import Path
from runpy import run_path
from unittest.mock import patch

from pydantic import ValidationError
from tremi_sdk import AsyncTremiApi, TremiApi, TremiEventError
from tremi_sdk._events_protocol import AuthenticateFrame, server_frame
from websockets.asyncio.server import serve

KEYS = json.loads(Path(__file__).with_name("environment-fixtures.json").read_text())["keys"]
KEY = KEYS["local"]
EVENT = {"type": "resource.changed", "resource": "runs"}


def check_wire_fixtures():
  """Check the generated validators against the same frames as Django and TypeScript."""
  fixtures = json.loads(Path(__file__).with_name("events-fixtures.json").read_text())
  for fixture in fixtures:
    validator = (
      AuthenticateFrame.model_validate_json
      if fixture["direction"] == "client"
      else server_frame.validate_json
    )
    try:
      validator(json.dumps(fixture["frame"]))
    except ValidationError:
      assert not fixture["valid"], fixture["name"]
    else:
      assert fixture["valid"], fixture["name"]


async def main():
  """Verify opening cancellation, both ID forms, reconnect, and safe auth failure."""
  authenticated = 0
  unexpected_connections = []

  async def socket_handler(socket):
    nonlocal authenticated
    received = json.loads(await socket.recv())
    assert received == {"type": "authenticate", "api_key": KEY}
    authenticated += 1
    await socket.send('{"type":"ready","version":1}')
    await socket.send(json.dumps(EVENT))
    await socket.send(json.dumps({**EVENT, "id": "run-1"}))
    await socket.close(code=1012)

  async def terminal_handler(socket):
    unexpected_connections.append(socket.request.path)
    await socket.recv()
    await socket.send('{"type":"error","code":"authentication_failed"}')
    await socket.close(code=4401)

  def blocking(base):
    client = TremiApi(token=KEY, base_url=base)
    try:
      with client.events.stream() as events:
        assert next(events).id is None
        assert next(events).id == "run-1"
    finally:
      client.events.close()

  observed_messages = []

  class Recorder(logging.Handler):
    def emit(self, record):
      observed_messages.append(record.getMessage())

  root = logging.getLogger()
  recorder = Recorder()
  old_level = root.level
  root.setLevel(logging.DEBUG)
  root.addHandler(recorder)
  quiet_server = logging.Logger("tremi.events.fixture", level=logging.WARNING)
  try:
    async with serve(socket_handler, "127.0.0.1", 0, logger=quiet_server) as server:
      base = f"http://127.0.0.1:{server.sockets[0].getsockname()[1]}"
      ready = []
      client = AsyncTremiApi(token=KEY, base_url=base)
      async with client.events.stream(on_ready=lambda: ready.append(True)) as events:
        assert (await anext(events)).id is None
        assert (await anext(events)).id == "run-1"
        assert (await anext(events)).id is None
        assert len(ready) == 2
      await asyncio.to_thread(blocking, base)
      assert authenticated >= 3

      token_requested = asyncio.Event()

      async def pending_token():
        token_requested.set()
        await asyncio.Future()

      pending = AsyncTremiApi(async_token=pending_token, base_url=base)
      async with pending.events.stream():
        await token_requested.wait()
      before = authenticated
      await asyncio.sleep(0)
      assert authenticated == before

    async with serve(terminal_handler, "127.0.0.1", 0, logger=quiet_server) as server:
      base = f"http://127.0.0.1:{server.sockets[0].getsockname()[1]}"
      async with AsyncTremiApi(token=KEY, base_url=base).events.stream() as events:
        try:
          await anext(events)
        except TremiEventError as error:
          assert error.code == "authentication_failed"
        else:
          raise AssertionError("Expected a terminal authentication failure")
        with suppress(StopAsyncIteration):
          await anext(events)
      assert len(unexpected_connections) == 1
  finally:
    root.removeHandler(recorder)
    root.setLevel(old_level)
  assert all(KEY[:12] not in message for message in observed_messages)


async def check_published_example(*, variant, held_read):
  """Hold ready response A until a runs event has published fresher response B."""
  loop = asyncio.get_running_loop()
  requested = asyncio.Queue()
  rendered = asyncio.Queue()
  release_old = asyncio.Event()
  ready_finished = asyncio.Event()
  run_id = "00000000-0000-4000-8000-000000000001"
  counts = {"list": 0, "detail": 0}

  async def respond(socket, request):
    if not request.path.startswith("/api/public/v1/runs/"):
      return None
    assert request.headers["Authorization"] == f"Bearer {KEY}"
    is_list = request.path.endswith("/runs/?limit=25")
    assert is_list or request.path == f"/api/public/v1/runs/{run_id}/"
    resource = "list" if is_list else "detail"
    counts[resource] += 1
    label = f"{resource}-{counts[resource]}"
    requested.put_nowait(label)
    if label == f"{held_read}-1":
      await release_old.wait()
    run = {
      "id": run_id,
      "status": "pending",
      "pursuit_status": "pending",
      "recipient": {
        "contact_names": [],
        "contact_name_fallback": None,
        "phone_number": None,
        "email": None,
      },
      "metadata": {"label": label},
      "acknowledgment": {
        "can_acknowledge": False,
        "has_action_failures": False,
        "requires_duplicate_confirmation": False,
      },
      "action_controls": {
        "has_in_flight": False,
        "can_resume_review": False,
        "review_action_id": None,
      },
    }
    body = {"count": 1, "next": None, "previous": None, "results": [run]} if is_list else run
    response = socket.respond(HTTPStatus.OK, json.dumps(body))
    del response.headers["Content-Type"]
    response.headers["Content-Type"] = "application/json"
    return response

  def capture_output(result):
    run = result[0] if isinstance(result, list) else result
    loop.call_soon_threadsafe(rendered.put_nowait, run.metadata["label"])

  async def handler(socket):
    assert json.loads(await socket.recv()) == {"type": "authenticate", "api_key": KEY}
    await socket.send('{"type":"ready","version":1}')
    assert await requested.get() == "list-1"
    if held_read == "detail":
      assert await rendered.get() == "list-1"
      assert await requested.get() == "detail-1"

    # An unrelated run ID refreshes the list. Matching and omitted IDs refresh both.
    await socket.send(json.dumps({**EVENT, "id": run_id}))
    assert await rendered.get() == "list-2"
    assert await rendered.get() == ("detail-1" if held_read == "list" else "detail-2")
    release_old.set()
    await ready_finished.wait()
    if held_read == "list":
      assert await rendered.get() == "detail-2"
    assert rendered.empty(), "The ready response overwrote fresher state"

    async def expect_reads(frame, labels):
      await socket.send(json.dumps(frame))
      for label in labels:
        assert await rendered.get() == label

    await expect_reads({**EVENT, "id": "another-run"}, ["list-3"])
    await expect_reads(EVENT, ["list-4", "detail-3"])
    assert counts == {"list": 4, "detail": 3}
    await socket.send('{"type":"error","code":"authentication_failed"}')
    await socket.close(code=4401)

  async def bounded_handler(socket):
    async with asyncio.timeout(5):
      await handler(socket)

  async with serve(bounded_handler, "127.0.0.1", 0, process_request=respond) as server:
    base = f"http://127.0.0.1:{server.sockets[0].getsockname()[1]}"
    watch_runs = run_path(
      Path(__file__).with_name(f"watch_runs_{variant}.py"), init_globals={"print": capture_output}
    )["watch_runs"]

    try:
      if variant == "async":
        client = AsyncTremiApi(token=KEY, base_url=base)
        original_stream = client.events.stream

        def observe_async_ready(*, on_ready):
          async def ready():
            await on_ready()
            ready_finished.set()

          return original_stream(on_ready=ready)

        client.events.stream = observe_async_ready
        await watch_runs(client, run_id)
      else:
        client = TremiApi(token=KEY, base_url=base)
        original_stream = client.events.stream

        def observe_sync_ready(*, on_ready):
          def ready():
            on_ready()
            loop.call_soon_threadsafe(ready_finished.set)

          return original_stream(on_ready=ready)

        client.events.stream = observe_sync_ready
        await asyncio.to_thread(watch_runs, client, run_id)
    except TremiEventError as error:
      assert error.code == "authentication_failed"
    else:
      raise AssertionError("Expected the example to receive the terminal error")
    finally:
      release_old.set()
      if variant == "sync":
        await asyncio.to_thread(client.events.close)


async def check_organization(variant):
  """Allow explicit organization reads across events and leave automatic reads idle."""
  organization_id = "00000000-0000-4000-8000-000000000002"
  organization = {
    "id": organization_id,
    "name": "Example Workspace",
    "timezone": "UTC",
    "access_key": {"name": "Reader", "scope": "read", "expires_at": None},
  }
  from tremi_sdk.types import PublicOrganization

  if "environment" in PublicOrganization.model_fields:
    organization["environment"] = {"name": "local", "app_url": "http://localhost:3000"}
  frame = {**EVENT, "resource": "organization", "id": organization_id}
  reads = 0

  def respond(socket, request):
    nonlocal reads
    if request.path.startswith("/ws/"):
      return None
    assert request.path == "/api/public/v1/organization/"
    assert request.headers["Authorization"] == f"Bearer {KEY}"
    reads += 1
    response = socket.respond(HTTPStatus.OK, json.dumps(organization))
    del response.headers["Content-Type"]
    response.headers["Content-Type"] = "application/json"
    return response

  async def handler(socket):
    assert json.loads(await socket.recv()) == {"type": "authenticate", "api_key": KEY}
    await socket.send('{"type":"ready","version":1}')
    await socket.send(json.dumps(frame))
    await socket.close(code=1012)

  def check(event, expected_reads):
    assert event.model_dump() == frame
    assert reads == expected_reads

  def blocking(base):
    client = TremiApi(token=KEY, base_url=base)
    with client.events.stream() as events:
      for expected_reads in range(2):
        check(next(events), expected_reads)
        assert client.organization.retrieve().model_dump(mode="json") == organization

  async with serve(handler, "127.0.0.1", 0, process_request=respond) as server:
    base = f"http://127.0.0.1:{server.sockets[0].getsockname()[1]}"
    if variant == "sync":
      await asyncio.to_thread(blocking, base)
    else:
      client = AsyncTremiApi(token=KEY, base_url=base)
      async with client.events.stream() as events:
        for expected_reads in range(2):
          check(await anext(events), expected_reads)
          assert (await client.organization.retrieve()).model_dump(mode="json") == organization
  assert reads == 2


async def check_environment_reconnect():
  """Reauthenticate with the next token at the same caller-selected origin."""
  tokens = iter([KEYS["staging"], KEYS["live"]])
  seen = []

  async def provide_token():
    return next(tokens)

  class Socket:
    def __init__(self, url, **kwargs):
      self.url = url
      self.frames = iter([{"type": "ready", "version": 1}, EVENT])

    async def __aenter__(self):
      return self

    async def __aexit__(self, *exc):
      pass

    async def send(self, text):
      seen.append((self.url, json.loads(text)["api_key"]))

    async def recv(self):
      frame = next(self.frames, None)
      if frame:
        return json.dumps(frame)
      if len(seen) == 1:
        raise OSError("Simulated disconnect")
      await asyncio.Future()

  with patch("tremi_sdk.events._NoRedirectConnection", Socket):
    client = AsyncTremiApi(async_token=provide_token, base_url="https://developer.example.test")
    async with client.events.stream() as events:
      await anext(events)
      await anext(events)
  assert seen == [
    ("wss://developer.example.test/ws/api/public/v1/events/", KEYS["staging"]),
    ("wss://developer.example.test/ws/api/public/v1/events/", KEYS["live"]),
  ]

  # Fern's resource serializer keeps the last case-insensitive override.
  # The events handshake must use the same header value.
  headers = {
    "Authorization": f"Bearer {KEYS['staging']}",
    "authorization": f"Bearer {KEYS['live']}",
  }
  with patch("tremi_sdk.events._NoRedirectConnection", Socket):
    client = AsyncTremiApi(token=KEYS["staging"], headers=headers)
    async with client.events.stream() as events:
      await anext(events)
  assert seen[-1] == ("wss://app.tremi.ai/ws/api/public/v1/events/", KEYS["live"])


async def check_rejected_credentials():
  """Reject invalid credentials and destinations before opening any socket."""
  custom = "https://developer.example.test"
  with patch("tremi_sdk.events._NoRedirectConnection") as connect:
    for label, base_url in (
      *(
        (label, custom)
        for label in (
          "unprefixed",
          "opaque",
          "unknown",
          "leading_space",
          "leading_nbsp",
          "double_bearer",
        )
      ),
      ("staging", None),
      ("local", None),
      ("staging", "https://app.tremi.ai"),
      ("local", "https://APP.TREMI.AI.:444"),
      ("live", ""),
    ):
      token = KEYS[label]

      async def provide_token(value=token):
        return value

      for client in (
        AsyncTremiApi(token=token, base_url=base_url),
        AsyncTremiApi(async_token=provide_token, base_url=base_url),
      ):
        async with client.events.stream() as events:
          try:
            await anext(events)
          except TremiEventError as exc:
            assert exc.code == "invalid_message"
          else:
            raise AssertionError("Expected the credential to fail before opening a socket.")
      connect.assert_not_called()


async def run():
  """Bound failures so package verification cannot hang on a pending read."""
  async with asyncio.timeout(15):
    check_wire_fixtures()
    await main()
    await check_environment_reconnect()
    await check_rejected_credentials()
    schema = json.loads(files("tremi_sdk").joinpath("public-events-schema.json").read_text())
    for variant in ("async", "sync"):
      for held_read in ("list", "detail"):
        await check_published_example(variant=variant, held_read=held_read)
      if "organization" in schema["$defs"]["PublicResourceName"]["enum"]:
        await check_organization(variant)


asyncio.run(run())
