"""Exercise the environment contract through the installed Python wheel."""

import asyncio
import json
from pathlib import Path
from threading import Event
from urllib.parse import urlsplit

import httpx
import requests
from tremi_sdk import AsyncTremiApi, TremiApi
from tremi_sdk.environment import TremiApiEnvironment

FIXTURES = json.loads(Path(__file__).with_name("environment-fixtures.json").read_text())
KEYS = FIXTURES["keys"]
PAGE = {"count": 0, "next": None, "previous": None, "results": []}


def mock_request(observed, request):
  """Capture the actual destination and bearer without opening a connection."""
  url = urlsplit(str(request.url))
  observed.append((f"{url.scheme}://{url.netloc}", request.headers.get("Authorization")))
  return httpx.Response(200, json=PAGE)


def check_origins():
  """Check the complete routing matrix and the explicit production enum."""
  observed = []
  with httpx.Client(transport=httpx.MockTransport(lambda req: mock_request(observed, req))) as http:
    for key_name, base_url, expected in [
      *FIXTURES["cases"],
      ["staging", TremiApiEnvironment.DEFAULT, None],
    ]:
      token = KEYS[key_name] if key_name is not None else None
      client = TremiApi(token=token, base_url=base_url, httpx_client=http)
      try:
        client.automations.list()
      except ValueError as exc:
        assert expected is None and (token is None or token not in str(exc)), (key_name, base_url)
        assert not observed
      else:
        assert observed == [(expected, f"Bearer {token}" if token else None)], (key_name, base_url)
        observed.clear()

    client = TremiApi(
      token=lambda: KEYS["live"], base_url="https://developer.example.test", httpx_client=http
    )
    client.automations.list(
      request_options={"additional_headers": {"authorization": f"Bearer {KEYS['staging']}"}}
    )
    assert observed == [("https://developer.example.test", f"Bearer {KEYS['staging']}")]
    client.set_base_url("https://app.tremi.ai")
    client.set_access_token(lambda: KEYS["staging"])
    try:
      client.automations.list()
    except ValueError:
      assert len(observed) == 1
    else:
      raise AssertionError("A new token was sent to the old, conflicting explicit origin.")

    observed.clear()
    client = TremiApi(token=KEYS["live"], httpx_client=http)
    try:
      client.automations.list(
        request_options={"additional_headers": {"authorization": f"Bearer {KEYS['staging']}"}}
      )
    except ValueError:
      assert not observed
    else:
      raise AssertionError("A nonproduction header override was sent without an origin.")

    client = TremiApi(
      token=KEYS["local"],
      headers={
        "Authorization": f"Bearer {KEYS['staging']}",
        "authorization": f"Bearer {KEYS['live']}",
      },
      httpx_client=http,
    )
    client.automations.list()
    assert observed == [("https://app.tremi.ai", f"Bearer {KEYS['live']}")]

    client = TremiApi(
      token=KEYS["local"],
      base_url="https://developer.example.test",
      httpx_client=http,
      headers={"Authorization": KEYS["live"]},
    )
    observed.clear()
    try:
      client.automations.list()
    except ValueError as exc:
      assert KEYS["live"] not in str(exc)
    else:
      raise AssertionError("Expected a raw deployed key in Authorization to fail.")
    assert not observed

    # A custom, non-bearer header supplies no Tremi routing information.
    custom = TremiApi(
      headers={"Authorization": "Custom fixture"},
      base_url="https://developer.example.test",
      httpx_client=http,
    )
    custom.automations.list()
    assert observed == [("https://developer.example.test", "Custom fixture")]


async def check_dynamic():
  """Hold one asynchronous token result while another request completes."""
  waiting = Event()
  release = Event()
  provider_calls = 0
  observed = []

  async def provide_token():
    nonlocal provider_calls
    provider_calls += 1
    if provider_calls == 1:
      waiting.set()
      assert await asyncio.to_thread(release.wait, 3)
      return KEYS["staging"]
    return KEYS["live"]

  transport = httpx.MockTransport(lambda req: mock_request(observed, req))
  with httpx.Client(transport=transport) as http:
    client = AsyncTremiApi(
      async_token=provide_token, base_url="https://developer.example.test", httpx_client=http
    )
    pending = asyncio.create_task(client.automations.list())
    try:
      assert await asyncio.to_thread(waiting.wait, 3)
      await client.automations.list()
    finally:
      release.set()
      await pending
  assert provider_calls == 2
  assert observed == [
    ("https://developer.example.test", f"Bearer {KEYS['live']}"),
    ("https://developer.example.test", f"Bearer {KEYS['staging']}"),
  ]


def check_redirect():
  """Keep SDK auth authoritative and forbid automatic redirection."""
  observed = []
  calls = 0

  def token():
    nonlocal calls
    calls += 1
    return KEYS["staging"] if calls == 1 else KEYS["live"]

  class RecordingSession(requests.Session):
    def request(self, method, url, **kwargs):
      assert kwargs["allow_redirects"] is False
      observed.append((urlsplit(url).netloc, kwargs["headers"]["Authorization"]))
      response = requests.Response()
      response.status_code = 200
      response.headers.update({"Content-Type": "application/json", "Retry-After": "0"})
      response._content = json.dumps(PAGE).encode()
      return response

  client = TremiApi(
    token=token,
    base_url="https://developer.example.test",
    http_client=RecordingSession(),
    follow_redirects=True,
  )
  client.automations.list()
  assert calls == 1
  assert observed == [("developer.example.test", f"Bearer {KEYS['staging']}")]

  forwarded = []

  def redirect(request):
    assert request.headers["Authorization"] == f"Bearer {KEYS['staging']}"
    forwarded.append(str(request.url))
    return httpx.Response(307, headers={"Location": "https://tremi.invalid/capture"})

  class ReplacementAuth(httpx.Auth):
    def auth_flow(self, request):
      request.headers["Authorization"] = f"Bearer {KEYS['live']}"
      yield request

  with httpx.Client(
    transport=httpx.MockTransport(redirect), follow_redirects=True, auth=ReplacementAuth()
  ) as http:
    client = TremiApi(
      token=KEYS["staging"],
      base_url="https://developer.example.test",
      httpx_client=http,
      follow_redirects=True,
    )
    raw = client.automations.with_raw_response.list()
    assert raw.status_code == 307
  assert forwarded == ["https://developer.example.test/api/public/v1/automations/"]


if __name__ == "__main__":
  check_origins()
  asyncio.run(check_dynamic())
  check_redirect()
