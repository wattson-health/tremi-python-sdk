"""Exercise the installed client with deterministic Tremi API response fixtures."""

import json
from importlib.resources import files
from uuid import UUID

import httpx2

from tremi_sdk import AuthenticatedClient

AUTOMATION = UUID("b5656554-ddb4-4553-a1fe-6f6cbc755201")
RUN = UUID("64fd279f-fc49-41b4-bd7a-434ca6491741")
attempts = 0


def reply(request):
    """Check bearer and idempotency headers while exercising documented response shapes."""
    global attempts
    assert request.headers["Authorization"] == "Bearer test-key"
    if request.url.path == "/__tremi_sdk_example__/":
        return httpx2.Response(200, json={"status": "ok"})
    if request.url.path == f"/api/public/v1/automations/{AUTOMATION}/bulk-runs/":
        return httpx2.Response(
            400, json={"valid": False, "metadata": {}, "errors": ["Invalid rows"], "rows": []}
        )
    if request.url.path == f"/api/public/v1/automations/{AUTOMATION}/runs/":
        assert request.headers["Idempotency-Key"] == "tremi-test"
        if json.loads(request.content)["inputs"] == {"required_field": None}:
            return httpx2.Response(400, json={"inputs": {"required_field": ["Required"]}})
        attempts += 1
        return httpx2.Response(
            201 if attempts == 1 else 200,
            headers={"Idempotent-Replay": "false" if attempts == 1 else "true"},
            json={
                "id": str(RUN),
                "automation_id": str(AUTOMATION),
                "automation_version": 1,
                "metadata": {},
                "status": "pending",
                "effective_scheduled_at": None,
                "scheduled_at": None,
                "started_at": None,
            },
        )
    if request.url.path == "/api/public/v1/runs/":
        assert sorted(request.url.params.multi_items()) == [
            ("metadata[external_id]", "0012"),
            ("ordering", "-created_at,updated_at"),
            ("status", "active"),
            ("status", "completed"),
        ]
    else:
        assert request.url.path == "/api/public/v1/automations/"
    return httpx2.Response(200, json={"count": 0, "next": None, "previous": None, "results": []})


source = json.loads(files("tremi_sdk").joinpath("provenance.json").read_text())
with AuthenticatedClient(
    base_url="https://example.invalid",
    token="test-key",
    httpx_args={"transport": httpx2.MockTransport(reply)},
) as client:
    if source["source_ref"] == "bootstrap":
        from tremi_sdk.api.example import synthetic_sdk_probe

        response = synthetic_sdk_probe.sync_detailed(client=client)
        assert response.status_code == 200 and response.parsed.status == "ok"
    else:
        from tremi_sdk.api.automations import (
            automations_bulk_runs_create,
            automations_list,
            automations_runs_create,
        )
        from tremi_sdk.api.runs import runs_list
        from tremi_sdk.models.public_automation_create_input import PublicAutomationCreateInput
        from tremi_sdk.models.public_automation_run_request import PublicAutomationRunRequest
        from tremi_sdk.models.public_bulk_run_preview import PublicBulkRunPreview
        from tremi_sdk.models.public_bulk_run_request import PublicBulkRunRequest

        from tremi_sdk.models.runs_list_metadata import RunsListMetadata
        from tremi_sdk.models.runs_list_ordering_item import RunsListOrderingItem
        from tremi_sdk.models.runs_list_status_item import RunsListStatusItem

        filtered = runs_list.sync_detailed(
            client=client,
            metadata=RunsListMetadata.from_dict({"external_id": "0012"}),
            ordering=[RunsListOrderingItem.VALUE_0, RunsListOrderingItem.UPDATED_AT],
            status=[RunsListStatusItem.ACTIVE, RunsListStatusItem.COMPLETED],
        )
        assert filtered.status_code == 200
        assert "id" not in [field.name for field in PublicAutomationCreateInput.__attrs_attrs__]
        response = automations_list.sync_detailed(client=client)
        assert response.status_code == 200 and response.parsed.next_ is None
        invalid = automations_runs_create.sync_detailed(
            AUTOMATION,
            client=client,
            body=PublicAutomationRunRequest.from_dict({"inputs": {"required_field": None}}),
            idempotency_key="tremi-test",
        )
        assert invalid.status_code == 400
        assert invalid.parsed.to_dict() == {"inputs": {"required_field": ["Required"]}}
        for status, replay in ((201, "false"), (200, "true")):
            accepted = automations_runs_create.sync_detailed(
                AUTOMATION,
                client=client,
                body=PublicAutomationRunRequest.from_dict({"inputs": {}}),
                idempotency_key="tremi-test",
            )
            assert accepted.status_code == status and accepted.headers["Idempotent-Replay"] == replay
            assert accepted.parsed.id == RUN
        batch = automations_bulk_runs_create.sync_detailed(
            AUTOMATION,
            client=client,
            body=PublicBulkRunRequest.from_dict(
                {"automation_version": 1, "timezone": "UTC", "spacing": {"mode": "normal"}, "rows": []}
            ),
            idempotency_key="tremi-batch-test",
        )
        assert batch.status_code == 400
        assert isinstance(batch.parsed, PublicBulkRunPreview) and not batch.parsed.valid
