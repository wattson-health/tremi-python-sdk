"""Smoke-test the SDK that was installed from the wheel.

The packager invokes this with an isolated Python interpreter after
installing the wheel. It takes no arguments and reads package provenance
to choose the production or bootstrap contract. The mock transport
checks requests without calling a Tremi deployment.
"""

import asyncio
import json
from collections import defaultdict
from importlib.metadata import version
from importlib.resources import files
from pathlib import Path

import httpx
from pydantic import ValidationError
from tremi_sdk import AsyncTremiApi, TremiApi
from tremi_sdk.errors import ApiError

KEYS = json.loads(Path(__file__).with_name("environment-fixtures.json").read_text())["keys"]
ID = "00000000-0000-4000-8000-000000000001"
ACTION = "00000000-0000-4000-8000-000000000002"
RUN = "00000000-0000-4000-8000-000000000003"
RUN_PATH = f"/api/public/v1/automations/{ID}/runs/"
RERUN_PATH = f"/api/public/v1/actions/{ACTION}/rerun/"
RUN_METADATA_PATH = f"/api/public/v1/runs/{RUN}/metadata/"
GROUP_METADATA_PATH = f"/api/public/v1/run-groups/{RUN}/metadata/"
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
  token = KEYS["live"] if expected_host == "app.tremi.ai" else KEYS["local"]
  assert request.headers["Authorization"] == f"Bearer {token}"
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
  if path in {RUN_METADATA_PATH, GROUP_METADATA_PATH}:
    assert request.method == "PATCH"
    return httpx.Response(200, json=body)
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


async def check_nullable_responses(client_type):
  """Exercise required nullable objects through the installed sync or async client."""
  from tremi_sdk import types
  from tremi_sdk.types import StrategyConfiguration

  async def check_response(route, call, payload, field, *, control=None, result_envelope=False):
    """Accept explicit null or a typed object and reject missing or malformed values."""

    def respond(request):
      assert (request.method, request.url.path) == route
      response = (
        {"request_id": ID, "status": "success", "result": wire_response}
        if result_envelope
        else wire_response
      )
      return httpx.Response(200, json=response)

    with httpx.Client(transport=httpx.MockTransport(respond)) as http:
      client = client_type(token=KEYS["live"], httpx_client=http)

      async def invoke():
        response = call(client)
        return await response if client_type is AsyncTremiApi else response

      wire_response = payload
      result = await invoke()
      if result_envelope:
        result = result.result
      assert field in result.model_fields_set
      invalid_responses = [
        ({key: value for key, value in payload.items() if key != field}, field),
        ({**payload, field: "not an object"}, field),
      ]
      if control:
        invalid_responses.append(control)
      for invalid, invalid_field in invalid_responses:
        wire_response = invalid
        try:
          await invoke()
        except ValidationError as error:
          (failure,) = error.errors()
          location = ("result", invalid_field) if result_envelope else (invalid_field,)
          assert failure["loc"] == location, (route, failure)
          assert (failure["type"] == "missing") == (invalid_field not in invalid), (route, failure)
        else:
          raise AssertionError(f"{route} accepted an invalid {invalid_field}")
    return result

  configuration = {
    "config": {
      "inputs": [],
      "trigger": {"type": "manual"},
      "pursuit": {"destinations": {}, "steps": []},
      "completion": {},
    },
  }
  state = {
    "published_version": None,
    "draft_revision": 0,
    "has_draft": False,
    "is_dirty": False,
    "publication": None,
    "published": configuration,
    "draft": None,
  }
  config_path = f"/api/public/v1/automations/{ID}/configuration/"
  retrieved = await check_response(
    ("GET", config_path),
    lambda client: client.automations.configuration_retrieve(ID),
    state,
    "draft",
    control=({**state, "published": None}, "published"),
  )
  assert retrieved.draft is None and retrieved.publication is None

  updated = await check_response(
    ("PUT", config_path),
    lambda client: client.automations.configuration_update(
      ID,
      expected_draft_revision=0,
      configuration=StrategyConfiguration.model_validate(configuration),
    ),
    {**state, "draft_revision": 1, "has_draft": True, "is_dirty": True, "draft": configuration},
    "draft",
  )
  assert isinstance(updated.draft, StrategyConfiguration)
  assert updated.draft.config.trigger.type == "manual" and updated.publication is None

  published = await check_response(
    ("POST", f"{config_path}publish/"),
    lambda client: client.automations.configuration_publish_create(
      ID, expected_draft_revision=1, idempotency_key="publish-mock"
    ),
    {
      **state,
      "published_version": 1,
      "draft_revision": 1,
      "publication": {"id": ACTION, "status": "published", "error_code": "", "error_message": ""},
    },
    "draft",
  )
  assert published.draft is None and published.publication.status == "published"

  session_route = ("GET", f"/api/public/v1/pipedream/connect-sessions/{ID}/")
  pending = await check_response(
    session_route,
    lambda client: client.pipedream.connect_sessions_retrieve(ID),
    {"status": "pending", "connection": None},
    "connection",
    control=({"connection": None}, "status"),
  )
  assert pending.status == "pending" and pending.connection is None
  connected = await check_response(
    session_route,
    lambda client: client.pipedream.connect_sessions_retrieve(ID),
    {
      "status": "connected",
      "connection": {
        "id": ACTION,
        "name": "Sample Pipedream connection",
        "provider": "pipedream",
        "environment": "test",
        "status": "active",
        "external_app_key": "example",
        "external_app_name": "Example",
        "external_account_id": "example-account",
        "validated_at": None,
        "error_code": "",
        "webhook_url": None,
      },
    },
    "connection",
  )
  assert connected.status == "connected" and connected.connection.id == ACTION

  # Preview builds can target revisions predating the managed operations API.
  if not hasattr(types, "MatchOperationResult"):
    return

  case = {
    "trigger": "explicit",
    "automation_context": {"fields": [{"key": "status", "label": "Status", "type": "string"}]},
    "interaction_context": {"facts": [{"key": "status", "value": "Pending"}]},
  }
  for destination in (None, {"page_ref": "estimate", "ref": "notes"}):
    checked = await check_response(
      ("POST", "/api/public/v1/ai/operations/match/"),
      lambda client: client.ai.operation_match(request_id=ID, case=case),
      {"matches": [], "summary": "No match", "destination": destination},
      "destination",
      result_envelope=True,
    )
    assert checked.model_dump()["destination"] == destination

  for model, field, payload in (
    (types.PopulationRow, "record", {"row_ref": "form", "slots": []}),
    (
      types.PreparedOperationResult,
      "destination",
      {"text": "Pending", "mode": "append", "reason": "Use the supplied result."},
    ),
  ):
    assert model.model_validate({**payload, field: None}).model_dump()[field] is None
    assert model.model_validate(
      {**payload, field: {"page_ref": "estimate", "ref": "notes"}}
    ).model_dump()[field] == {"page_ref": "estimate", "ref": "notes"}
    for invalid in (payload, {**payload, field: "not an object"}):
      try:
        model.model_validate(invalid)
      except ValidationError as error:
        assert error.errors()[0]["loc"] == (field,)
      else:
        raise AssertionError(f"{model.__name__} accepted an invalid {field}")


with httpx.Client(transport=httpx.MockTransport(response_for)) as http:
  sdk = TremiApi(token=KEYS["live"], httpx_client=http)
  source = json.loads(files("tremi_sdk").joinpath("provenance.json").read_text())
  if source["source_ref"] == "bootstrap":
    assert sdk.example.synthetic_sdk_probe().status == "ok"
    expected_host = "api.example.test"
    overridden = TremiApi(
      token=KEYS["local"], base_url="https://api.example.test", httpx_client=http
    )
    assert overridden.example.synthetic_sdk_probe().status == "ok"
    raise SystemExit(0)
  page = sdk.automations.list(limit=10)
  assert page.count == 0 and page.next is None and page.previous is None
  assert len(requests[("/api/public/v1/automations/", None)]) == 1

  metadata = json.dumps({"source": {"system": "crm"}, "reviewed": False})
  queried = sdk.runs.list(
    metadata=metadata,
    ordering=["-created_at", "updated_at"],
    status=["active", "completed"],
  )
  assert queried.count == 0
  params = requests[("/api/public/v1/runs/", None)][0]["query"]
  expected = [
    ("metadata", metadata),
    ("ordering", "-created_at,updated_at"),
    ("status", "active"),
    ("status", "completed"),
  ]

  assert sorted(params) == sorted(expected), params

  assert sdk.run_groups.list(metadata=metadata).count == 0
  assert requests[("/api/public/v1/run-groups/", None)][-1]["query"] == [("metadata", metadata)]

  update = {"source": {"system": "crm"}, "values": ["0012", False, 0, None]}
  assert sdk.runs.metadata_partial_update(RUN, metadata=update).metadata == update
  assert sdk.run_groups.metadata_partial_update(RUN, metadata=update).metadata == update
  for path in (RUN_METADATA_PATH, GROUP_METADATA_PATH):
    assert requests[(path, None)][-1]["body"] == {"metadata": update}

  expected_host = "api.example.test"
  overridden = TremiApi(token=KEYS["local"], base_url="https://api.example.test", httpx_client=http)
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

for client_type in (TremiApi, AsyncTremiApi):
  asyncio.run(check_nullable_responses(client_type))

print(
  json.dumps(
    {
      "default_host_verified_via_mock": "https://app.tremi.ai",
      "nullable_pagination": True,
      "nullable_configuration_and_connect_sessions": ["sync", "async"],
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
