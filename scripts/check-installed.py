"""Smoke-test the SDK that was installed from the wheel.

The packager invokes this with an isolated Python interpreter after
installing the wheel. It takes no arguments and reads package provenance
to choose the production or bootstrap contract. The mock transport
checks requests without calling a Tremi deployment.
"""

import json
from collections import defaultdict
from importlib.metadata import version
from importlib.resources import files

import httpx
from tremi_sdk import TremiApi
from tremi_sdk.errors import ApiError

ID = "00000000-0000-4000-8000-000000000001"
ACTION = "00000000-0000-4000-8000-000000000002"
RUN = "00000000-0000-4000-8000-000000000003"
RUN_PATH = f"/api/public/v1/automations/{ID}/runs/"
RERUN_PATH = f"/api/public/v1/actions/{ACTION}/rerun/"
PAGE = {"count": 0, "next": None, "previous": None, "results": []}
ERROR = {"inputs": {"email": ["Required"]}}
RECEIPT = {
  "id": RUN,
  "automation_id": ID,
  "automation_version": 1,
  "metadata": {},
  "status": "pending",
  "effective_scheduled_at": None,
  "scheduled_at": None,
  "started_at": None,
}
installed_version = version("tremi-sdk")
requests = defaultdict(list)
expected_host = "app.tremi.ai"


def response_for(request):
  """Serve synthetic Tremi responses and check the installed client request."""
  assert request.url.host == expected_host
  assert request.headers["Authorization"] == "Bearer mock-token"
  assert request.headers["X-Fern-SDK-Version"] == installed_version
  assert request.headers["User-Agent"] == f"tremi-sdk/{installed_version}"
  key = request.headers.get("Idempotency-Key")
  body = json.loads(request.content) if request.content else None
  path = request.url.path
  count = len(requests[(path, key)])
  requests[(path, key)].append(
    {
      "key": key,
      "query": request.url.params.multi_items(),
      "body": body,
    }
  )
  if path == "/__tremi_sdk_example__/":
    return httpx.Response(200, json={"status": "ok"})
  if path == "/api/public/v1/automations/":
    return httpx.Response(200, json=PAGE)
  if path in {"/api/public/v1/runs/", "/api/public/v1/run-groups/"}:
    return httpx.Response(200, json=PAGE)
  if path == RUN_PATH and key == "run-validation":
    return httpx.Response(400, json=ERROR)
  if path == RUN_PATH:
    if count == 0:
      return httpx.Response(503, json={"detail": "Transient"}, headers={"Retry-After": "0"})
    replay = count >= 2
    return httpx.Response(
      200 if replay else 201, json=RECEIPT, headers={"Idempotent-Replay": str(replay).lower()}
    )
  assert path == RERUN_PATH
  return httpx.Response(503, json={"detail": "Permanent"}, headers={"Retry-After": "0"})


with httpx.Client(transport=httpx.MockTransport(response_for)) as http:
  sdk = TremiApi(token="mock-token", httpx_client=http)
  source = json.loads(files("tremi_sdk").joinpath("provenance.json").read_text())
  if source["source_ref"] == "bootstrap":
    assert sdk.example.synthetic_sdk_probe().status == "ok"
    expected_host = "api.example.test"
    overridden = TremiApi(
      token="mock-token", base_url="https://api.example.test", httpx_client=http
    )
    assert overridden.example.synthetic_sdk_probe().status == "ok"
    raise SystemExit(0)
  page = sdk.automations.list(limit=10)
  assert page.count == 0 and page.next is None and page.previous is None
  assert len(requests[("/api/public/v1/automations/", None)]) == 1

  queried = sdk.runs.list(
    metadata={"external_id": "0012"},
    ordering=["-created_at", "updated_at"],
    status=["active", "completed"],
  )
  assert queried.count == 0
  params = requests[("/api/public/v1/runs/", None)][0]["query"]
  expected = [
    ("metadata[external_id]", "0012"),
    ("ordering", "-created_at,updated_at"),
    ("status", "active"),
    ("status", "completed"),
  ]

  assert sorted(params) == sorted(expected), params

  expected_host = "api.example.test"
  overridden = TremiApi(token="mock-token", base_url="https://api.example.test", httpx_client=http)
  assert overridden.automations.list(limit=10).count == 0
  expected_host = "app.tremi.ai"

  try:
    sdk.automations.with_raw_response.runs_create(
      ID,
      idempotency_key="run-retry",
      inputs={},
    )
  except ApiError as error:
    assert error.status_code == 503 and len(requests[(RUN_PATH, "run-retry")]) == 1
  else:
    raise AssertionError("The keyed write should send only once by default")
  for expected_code, expected_replay in ((201, "false"), (200, "true")):
    raw = sdk.automations.with_raw_response.runs_create(ID, idempotency_key="run-retry", inputs={})
    assert raw.status_code == expected_code
    assert {k.lower(): v for k, v in raw.headers.items()}["idempotent-replay"] == expected_replay
    assert str(raw.data.id) == RUN
  run_requests = requests[(RUN_PATH, "run-retry")]
  assert len(run_requests) == 3 and all(req["body"] == {"inputs": {}} for req in run_requests)

  try:
    sdk.automations.runs_create(ID, idempotency_key="run-validation", inputs={"email": None})
  except ApiError as error:
    validation = {"class": type(error).__name__, "status": error.status_code, "body": error.body}
    assert error.status_code == 400 and error.body == ERROR, validation
    assert len(requests[(RUN_PATH, "run-validation")]) == 1
  else:
    raise AssertionError("Expected documented validation error")

  try:
    sdk.actions.rerun_create(ACTION)
  except ApiError as error:
    assert error.status_code == 503
  else:
    raise AssertionError("Expected final HTTP 503")

  default_rerun_attempts = len(requests[(RERUN_PATH, None)])
  assert default_rerun_attempts == 1, default_rerun_attempts
  try:
    sdk.actions.rerun_create(ACTION, request_options={"max_retries": 0})
  except ApiError as error:
    assert error.status_code == 503
  else:
    raise AssertionError("Expected final HTTP 503 with retries disabled")
  disabled_rerun_attempts = len(requests[(RERUN_PATH, None)]) - default_rerun_attempts
  assert disabled_rerun_attempts == 1

print(
  json.dumps(
    {
      "default_host_verified_via_mock": "https://app.tremi.ai",
      "nullable_pagination": True,
      "query_wire": params,
      "query_matches_contract": sorted(params) == sorted(expected),
      "url_override_verified_via_mock": "https://api.example.test",
      "idempotency_key_and_body_preserved": True,
      "replay_status_and_headers": [[201, "false"], [200, "true"]],
      "validation": validation,
      "non_keyed_post_http_503_default_attempts": default_rerun_attempts,
      "non_keyed_post_http_503_retries_off_attempts": disabled_rerun_attempts,
    },
    indent=2,
  )
)
