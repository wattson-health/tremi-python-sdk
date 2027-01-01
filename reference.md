# Reference

## ActionsClient

<details><summary><code>client.actions.retrieve(...)</code></summary>

`GET /api/public/v1/actions/{action_id}/`

Get an action execution

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.actions.retrieve(
    action_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `action_id` (required)

</details>

<details><summary><code>client.actions.rerun_create(...)</code></summary>

`POST /api/public/v1/actions/{action_id}/rerun/`

Rerun an action

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.actions.rerun_create(
    action_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `action_id` (required)

</details>

<details><summary><code>client.actions.resume_create(...)</code></summary>

`POST /api/public/v1/actions/{action_id}/resume/`

Resume a suspended manual action

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.actions.resume_create(
    action_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    suspension_paused_at="2026-12-12T09:03:00.987654Z",
)
```

**Parameters:**

- `action_id` (required)

</details>

<details><summary><code>client.actions.skip_retrieve(...)</code></summary>

`GET /api/public/v1/actions/{action_id}/skip/`

Check whether an action can be skipped

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.actions.skip_retrieve(
    action_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `action_id` (required)

</details>

<details><summary><code>client.actions.skip_create(...)</code></summary>

`POST /api/public/v1/actions/{action_id}/skip/`

Skip an action

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.actions.skip_create(
    action_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    analysis_revision=5,
    acknowledgment_revision=10,
    observed_action_version="observed_action_version",
)
```

**Parameters:**

- `action_id` (required)

</details>

## AiClient

<details><summary><code>client.ai.cancel(...)</code></summary>

`POST /api/public/v1/ai/{request_id}/cancel/`

Cancel a managed operation

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.ai.cancel(
    request_id='a5b134b0-8d75-40ce-87d6-000000000013',
)
```

**Parameters:**

- `request_id` (required)

</details>

<details><summary><code>client.ai.operation_action_design(...)</code></summary>

`POST /api/public/v1/ai/operations/action-design/`

Design one completion action

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.ai.operation_action_design(
    request_id='a5b134b0-8d75-40ce-87d6-000000000007',
    case={'trigger': 'explicit',
     'automation_context': {'working_draft': {'name': 'Send a follow-up email',
                                              'config': {'schema_version': 1,
                                                         'inputs': [{'key': 'email',
                                                                     'label': 'Email '
                                                                              'address',
                                                                     'type': 'email'}],
                                                         'trigger': {'type': 'manual'},
                                                         'completion': {},
                                                         'pursuit': {'destinations': {'email_input': 'email'},
                                                                     'steps': [{'key': 'follow_up',
                                                                                'channel': 'email',
                                                                                'subject': 'Follow-up',
                                                                                'body': 'Thanks '
                                                                                        'for '
                                                                                        'your '
                                                                                        'time.'}]}},
                                              'description': 'Send a customer '
                                                             'follow-up.'}},
     'user_intent': {'action_kind': 'flag_for_review',
                     'edit': 'add',
                     'goal': 'Flag completed follow-ups for staff review.'}},
)
```

</details>

<details><summary><code>client.ai.operation_analysis(...)</code></summary>

`POST /api/public/v1/ai/operations/analysis/`

Answer a question from selected run evidence

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.ai.operation_analysis(
    request_id='a5b134b0-8d75-40ce-87d6-000000000008',
    case={'trigger': 'explicit',
     'automation_context': {'automation_id': 'a703d384-0b82-46b3-868e-5cc179f05a17'},
     'user_intent': {'goal': 'Which follow-ups received a reply? Cite the '
                             'supporting evidence.'}},
)
```

</details>

<details><summary><code>client.ai.operation_author(...)</code></summary>

`POST /api/public/v1/ai/operations/author/`

Author a workflow for review

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.ai.operation_author(
    request_id='a5b134b0-8d75-40ce-87d6-000000000004',
    case={'trigger': 'explicit',
     'user_intent': {'goal': 'Draft a manual email reminder using the customer’s '
                             'email address and estimate number.'}},
)
```

</details>

<details><summary><code>client.ai.operation_communication_design(...)</code></summary>

`POST /api/public/v1/ai/operations/communication-design/`

Design one communication step

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.ai.operation_communication_design(
    request_id='a5b134b0-8d75-40ce-87d6-000000000005',
    case={'trigger': 'explicit',
     'user_intent': {'channel': 'email',
                     'goal': 'Draft an email requesting a delivery date.',
                     'edit': 'add'}},
)
```

</details>

<details><summary><code>client.ai.operations_configuration(...)</code></summary>

`GET /api/public/v1/ai/operations/configuration/`

Inspect operation availability

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.ai.operations_configuration()
```

</details>

<details><summary><code>client.ai.operation_discover(...)</code></summary>

`POST /api/public/v1/ai/operations/discover/`

Find published workflows and ideas

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.ai.operation_discover(
    request_id='a5b134b0-8d75-40ce-87d6-000000000002',
    case={'trigger': 'explicit',
     'user_intent': {'goal': 'Find a published automation for sending estimate '
                             'reminders.'}},
)
```

</details>

<details><summary><code>client.ai.operation_discover_records(...)</code></summary>

`POST /api/public/v1/ai/operations/discover-records/`

Discover repeated records and their sources

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.ai.operation_discover_records(
    request_id='6d35ad91-ee9c-46d2-b745-2d30dd24b777',
    case={'trigger': 'explicit',
     'page_context': {'active_page_ref': 'contacts',
                      'pages': [{'ref': 'contacts',
                                 'origin': 'https://example.test',
                                 'complete': True,
                                 'nodes': [{'ref': 'table',
                                            'kind': 'table',
                                            'label': 'contacts'},
                                           {'ref': 'row-a',
                                            'kind': 'row',
                                            'parent': 'table'},
                                           {'ref': 'a-name',
                                            'kind': 'cell',
                                            'parent': 'row-a',
                                            'label': 'name',
                                            'label_ref': 'label-name'},
                                           {'ref': 'a-mobile',
                                            'kind': 'cell',
                                            'parent': 'row-a',
                                            'label': 'mobile',
                                            'label_ref': 'label-mobile'},
                                           {'ref': 'a-email',
                                            'kind': 'cell',
                                            'parent': 'row-a',
                                            'label': 'email',
                                            'label_ref': 'label-email'},
                                           {'ref': 'row-b',
                                            'kind': 'row',
                                            'parent': 'table'},
                                           {'ref': 'b-name',
                                            'kind': 'cell',
                                            'parent': 'row-b',
                                            'label_ref': 'label-name'},
                                           {'ref': 'b-mobile',
                                            'kind': 'cell',
                                            'parent': 'row-b',
                                            'label_ref': 'label-mobile'}]}]}},
)
```

</details>

<details><summary><code>client.ai.operation_findings(...)</code></summary>

`POST /api/public/v1/ai/operations/findings/`

Suggest additional conversation findings

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.ai.operation_findings(
    request_id='a5b134b0-8d75-40ce-87d6-000000000006',
    case={'trigger': 'explicit',
     'user_intent': {'channel': 'call',
                     'goal': 'Capture the preferred collection date when the '
                             'customer confirms it.'},
     'interaction_context': {'excluded_findings': ['customer_phone']}},
)
```

</details>

<details><summary><code>client.ai.operation_match(...)</code></summary>

`POST /api/public/v1/ai/operations/match/`

Match workflow inputs to exact sources

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.ai.operation_match(
    request_id='a5b134b0-8d75-40ce-87d6-000000000003',
    case={'trigger': 'explicit',
     'automation_context': {'fields': [{'key': 'approval_status',
                                        'label': 'Prior authorization',
                                        'type': 'string'}]},
     'page_context': {'active_page_ref': 'estimate-17',
                      'pages': [{'ref': 'estimate-17',
                                 'origin': 'https://example.test',
                                 'complete': True,
                                 'nodes': [{'ref': 'approval',
                                            'kind': 'text',
                                            'label': 'Prior authorization',
                                            'text': 'Pending'}]}]},
     'user_intent': {'goal': 'Read the prior authorization status on the active '
                             'estimate.'},
     'interaction_context': {'source_descriptors': [{'source': {'type': 'field',
                                                                'page_ref': 'estimate-17',
                                                                'ref': 'approval'},
                                                     'label': 'Prior '
                                                              'authorization',
                                                     'input_keys': ['approval_status']}]}},
)
```

</details>

<details><summary><code>client.ai.operation_output_mappings(...)</code></summary>

`POST /api/public/v1/ai/operations/output-mappings/`

Match approved findings to editable targets

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.ai.operation_output_mappings(
    request_id='a5b134b0-8d75-40ce-87d6-000000000010',
    case={'trigger': 'explicit',
     'page_context': {'active_page_ref': 'estimate-17',
                      'pages': [{'ref': 'estimate-17',
                                 'origin': 'https://example.test',
                                 'complete': True,
                                 'nodes': [{'ref': 'notes',
                                            'kind': 'control',
                                            'control_type': 'textarea',
                                            'label': 'Internal notes',
                                            'editable': True}]}]},
     'interaction_context': {'findings': [{'ref': 'approval-status',
                                           'key': 'approval_status',
                                           'label': 'Prior authorization',
                                           'type': 'string'}]}},
)
```

</details>

<details><summary><code>client.ai.operation_populate(...)</code></summary>

`POST /api/public/v1/ai/operations/populate/`

Propose workflow inputs from approved source descriptors

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.ai.operation_populate(
    request_id='a5b134b0-8d75-40ce-87d6-000000000011',
    case={'trigger': 'explicit',
     'automation_context': {'fields': [{'key': 'approval_status',
                                        'label': 'Prior authorization',
                                        'type': 'string'}]},
     'page_context': {'active_page_ref': 'estimate-17',
                      'pages': [{'ref': 'estimate-17',
                                 'origin': 'https://example.test',
                                 'complete': True,
                                 'nodes': [{'ref': 'approval',
                                            'kind': 'text',
                                            'label': 'Prior authorization'}]}]},
     'user_intent': {'population_action': 'suggest'},
     'interaction_context': {'rows': [{'row_ref': 'estimate-form',
                                       'record': None,
                                       'page_ref': 'estimate-17',
                                       'input_keys': ['approval_status'],
                                       'states': [{'key': 'approval_status',
                                                   'state': 'blank'}],
                                       'sources': [{'type': 'field',
                                                    'page_ref': 'estimate-17',
                                                    'ref': 'approval'}],
                                       'compatibility': [{'key': 'approval_status',
                                                          'source': {'type': 'field',
                                                                     'page_ref': 'estimate-17',
                                                                     'ref': 'approval'},
                                                          'state': 'compatible'}]}]}},
)
```

</details>

<details><summary><code>client.ai.operation_prepare(...)</code></summary>

`POST /api/public/v1/ai/operations/prepare/`

Prepare result text for review

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.ai.operation_prepare(
    request_id='a5b134b0-8d75-40ce-87d6-000000000009',
    case={'trigger': 'explicit',
     'user_intent': {'goal': 'Draft a concise internal note for the estimate.'},
     'interaction_context': {'selected_text': 'Prior authorization is pending.'}},
)
```

</details>

<details><summary><code>client.ai.operation_recommend(...)</code></summary>

`POST /api/public/v1/ai/operations/recommend/`

Recommend published automations

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.ai.operation_recommend(
    request_id='a5b134b0-8d75-40ce-87d6-000000000001',
    case={'trigger': 'automatic',
     'page_context': {'active_page_ref': 'estimate-17',
                      'pages': [{'ref': 'estimate-17',
                                 'origin': 'https://example.test',
                                 'complete': True,
                                 'nodes': [{'ref': 'heading',
                                            'kind': 'heading',
                                            'text': 'Open estimates'}]}]}},
)
```

</details>

## AutomationsClient

<details><summary><code>client.automations.list(...)</code></summary>

`GET /api/public/v1/automations/`

List automations

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.automations.list(
    limit=9,
    offset=6,
    metadata='{"external_system": {"name": "crm"}}',
    ordering=['-updated_at'],
)
```

**Parameters:**

- `limit`
- `metadata`
- `offset`
- `ordering`

</details>

<details><summary><code>client.automations.create(...)</code></summary>

`POST /api/public/v1/automations/`

Create an automation draft

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.automations.create(
    name='Send a follow-up email',
    config={'schema_version': 1,
     'inputs': [{'key': 'email', 'label': 'Email address', 'type': 'email'}],
     'trigger': {'type': 'manual'},
     'completion': {},
     'pursuit': {'destinations': {'email_input': 'email'},
                 'steps': [{'key': 'follow_up',
                            'channel': 'email',
                            'subject': 'Follow-up',
                            'body': 'Thanks for your time.'}]}},
)
```

</details>

<details><summary><code>client.automations.retrieve(...)</code></summary>

`GET /api/public/v1/automations/{automation_id}/`

Get an automation

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.automations.retrieve(
    automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `automation_id` (required)

</details>

<details><summary><code>client.automations.partial_update(...)</code></summary>

`PATCH /api/public/v1/automations/{automation_id}/`

Update an automation's name or description

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.automations.partial_update(
    automation_id='9e87fed6-5634-4f62-b06c-f71f2c14463f',
    name='Follow up with contacts',
)
```

**Parameters:**

- `automation_id` (required)

</details>

<details><summary><code>client.automations.activation_preflight_retrieve(...)</code></summary>

`GET /api/public/v1/automations/{automation_id}/activation-preflight/`

Check whether an automation can be enabled

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.automations.activation_preflight_retrieve(
    automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    expected_draft_revision=2,
)
```

**Parameters:**

- `automation_id` (required)
- `expected_draft_revision`

</details>

<details><summary><code>client.automations.bulk_runs_create(...)</code></summary>

`POST /api/public/v1/automations/{automation_id}/bulk-runs/`

Submit a batch of automation runs

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.automations.bulk_runs_create(
    automation_id='9e87fed6-5634-4f62-b06c-f71f2c14463f',
    idempotency_key='96cc9dfc-e428-4b15-bb5f-cf552f50524f',
    timezone='UTC',
    spacing={'mode': 'normal'},
    rows=[{'row_id': 'contact-1',
      'position': 0,
      'inputs': {'email': 'contact@example.test'}}],
    automation_version=1,
)
```

**Parameters:**

- `automation_id` (required)
- `idempotency_key` (required)

</details>

<details><summary><code>client.automations.bulk_runs_validate_create(...)</code></summary>

`POST /api/public/v1/automations/{automation_id}/bulk-runs/validate/`

Validate a batch of automation runs

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.automations.bulk_runs_validate_create(
    automation_id='9e87fed6-5634-4f62-b06c-f71f2c14463f',
    timezone='UTC',
    spacing={'mode': 'normal'},
    rows=[{'row_id': 'contact-1',
      'position': 0,
      'inputs': {'email': 'contact@example.test'}}],
    automation_version=1,
)
```

**Parameters:**

- `automation_id` (required)

</details>

<details><summary><code>client.automations.configuration_retrieve(...)</code></summary>

`GET /api/public/v1/automations/{automation_id}/configuration/`

Get an automation's configuration

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.automations.configuration_retrieve(
    automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `automation_id` (required)

</details>

<details><summary><code>client.automations.configuration_update(...)</code></summary>

`PUT /api/public/v1/automations/{automation_id}/configuration/`

Save an automation draft

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.automations.configuration_update(
    automation_id='9e87fed6-5634-4f62-b06c-f71f2c14463f',
    expected_draft_revision=1,
    configuration={'config': {'schema_version': 1,
                'inputs': [{'key': 'email',
                            'label': 'Email address',
                            'type': 'email'}],
                'trigger': {'type': 'manual'},
                'completion': {},
                'pursuit': {'destinations': {'email_input': 'email'},
                            'steps': [{'key': 'follow_up',
                                       'channel': 'email',
                                       'subject': 'Follow-up',
                                       'body': 'Thanks for your time.'}]}}},
)
```

**Parameters:**

- `automation_id` (required)

</details>

<details><summary><code>client.automations.configuration_preflight_create(...)</code></summary>

`POST /api/public/v1/automations/{automation_id}/configuration/preflight/`

Check whether a draft can be published

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.automations.configuration_preflight_create(
    automation_id='9e87fed6-5634-4f62-b06c-f71f2c14463f',
    expected_draft_revision=1,
)
```

**Parameters:**

- `automation_id` (required)

</details>

<details><summary><code>client.automations.configuration_publish_create(...)</code></summary>

`POST /api/public/v1/automations/{automation_id}/configuration/publish/`

Publish an automation draft

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.automations.configuration_publish_create(
    automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    expected_draft_revision=2,
    idempotency_key="47efaba0-5dde-418e-956d-7a03bb715aa6",
)
```

**Parameters:**

- `automation_id` (required)

</details>

<details><summary><code>client.automations.configuration_versions_retrieve(...)</code></summary>

`GET /api/public/v1/automations/{automation_id}/configuration/versions/{version}/`

Read a published configuration version

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.automations.configuration_versions_retrieve(
    automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    version=3,
)
```

**Parameters:**

- `automation_id` (required)
- `version` (required)

</details>

<details><summary><code>client.automations.disable_create(...)</code></summary>

`POST /api/public/v1/automations/{automation_id}/disable/`

Disable an automation

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.automations.disable_create(
    automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `automation_id` (required)

</details>

<details><summary><code>client.automations.enable_create(...)</code></summary>

`POST /api/public/v1/automations/{automation_id}/enable/`

Enable an automation

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.automations.enable_create(
    automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `automation_id` (required)

</details>

<details><summary><code>client.automations.metadata_partial_update(...)</code></summary>

`PATCH /api/public/v1/automations/{automation_id}/metadata/`

Update automation metadata

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.automations.metadata_partial_update(
    automation_id='9e87fed6-5634-4f62-b06c-f71f2c14463f',
    metadata={'external_system': {'name': 'crm'}, 'reviewed': True},
)
```

**Parameters:**

- `automation_id` (required)

</details>

<details><summary><code>client.automations.runs_create(...)</code></summary>

`POST /api/public/v1/automations/{automation_id}/runs/`

Start an automation run

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.automations.runs_create(
    automation_id='9e87fed6-5634-4f62-b06c-f71f2c14463f',
    idempotency_key='96cc9dfc-e428-4b15-bb5f-cf552f50524f',
    inputs={'email': 'contact@example.test'},
)
```

**Parameters:**

- `automation_id` (required)
- `idempotency_key` (required)

</details>

<details><summary><code>client.automations.test_dispatch_create(...)</code></summary>

`POST /api/public/v1/automations/{automation_id}/test-dispatch/`

Send one real test communication

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.automations.test_dispatch_create(
    automation_id='9e87fed6-5634-4f62-b06c-f71f2c14463f',
    pursuit_step_key='follow_up',
    expected_published_version=1,
    expected_preview_digest='0000000000000000000000000000000000000000000000000000000000000000',
    idempotency_key='96cc9dfc-e428-4b15-bb5f-cf552f50524f',
    inputs={'email': 'contact@example.test'},
)
```

**Parameters:**

- `automation_id` (required)
- `idempotency_key` (required)

</details>

<details><summary><code>client.automations.test_preview_create(...)</code></summary>

`POST /api/public/v1/automations/{automation_id}/test-preview/`

Preview one saved communication

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.automations.test_preview_create(
    automation_id='9e87fed6-5634-4f62-b06c-f71f2c14463f',
    pursuit_step_key='follow_up',
    expected_published_version=1,
    inputs={'email': 'contact@example.test'},
)
```

**Parameters:**

- `automation_id` (required)

</details>

<details><summary><code>client.automations.setup_options_create(...)</code></summary>

`POST /api/public/v1/automations/setup-options/`

Find compatible setup resources

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.automations.setup_options_create(
    slot={
        "key": "key",
        "label": "label",
        "kind": "connection"
    },
)
```

</details>

<details><summary><code>client.automations.validate_create(...)</code></summary>

`POST /api/public/v1/automations/validate/`

Validate an automation configuration

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.automations.validate_create(
    config={'schema_version': 1,
     'inputs': [{'key': 'email', 'label': 'Email address', 'type': 'email'}],
     'trigger': {'type': 'manual'},
     'completion': {},
     'pursuit': {'destinations': {'email_input': 'email'},
                 'steps': [{'key': 'follow_up',
                            'channel': 'email',
                            'subject': 'Follow-up',
                            'body': 'Thanks for your time.'}]}},
)
```

</details>

## CapabilitiesClient

<details><summary><code>client.capabilities.apps_retrieve(...)</code></summary>

`GET /api/public/v1/capabilities/apps/`

Find provider apps

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.capabilities.apps_retrieve(
    provider="provider",
    connection="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    cursor="cursor",
    limit=3,
    search="search",
)
```

**Parameters:**

- `provider` (required)
- `connection`
- `cursor`
- `limit`
- `search`

</details>

<details><summary><code>client.capabilities.components_retrieve(...)</code></summary>

`GET /api/public/v1/capabilities/components/`

Find available actions and triggers

#### 🔌 Usage

```python
from tremi_sdk import TremiApi
from tremi_sdk.types import CapabilitiesComponentsRetrieveRequestKind

client = TremiApi(
    token="YOUR_TOKEN",
)
client.capabilities.components_retrieve(
    kind="event",
    provider="provider",
    app_key="app_key",
    connection="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    search="search",
)
```

**Parameters:**

- `kind` (required)
- `provider` (required)
- `app_key`
- `connection`
- `search`

</details>

<details><summary><code>client.capabilities.components_configuration_retrieve(...)</code></summary>

`GET /api/public/v1/capabilities/components/{component_key}/configuration/`

Get configuration fields for a component

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.capabilities.components_configuration_retrieve(
    component_key="component_key",
    provider="provider",
    version="version",
    connection="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `component_key` (required)
- `provider` (required)
- `version` (required)
- `connection`

</details>

<details><summary><code>client.capabilities.components_configuration_bundle_retrieve(...)</code></summary>

`GET /api/public/v1/capabilities/components/{component_key}/configuration-bundle/`

Get configuration fields and choices

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.capabilities.components_configuration_bundle_retrieve(
    component_key="component_key",
    connection="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    provider="provider",
    version="version",
    configuration_state_id="configuration_state_id",
    configured_properties="configured_properties",
)
```

**Parameters:**

- `component_key` (required)
- `connection` (required)
- `provider` (required)
- `version` (required)
- `configuration_state_id`
- `configured_properties`

</details>

<details><summary><code>client.capabilities.components_properties_options_retrieve(...)</code></summary>

`GET /api/public/v1/capabilities/components/{component_key}/properties/{property_key}/options/`

List choices for a configuration field

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.capabilities.components_properties_options_retrieve(
    component_key="component_key",
    property_key="property_key",
    provider="provider",
    version="version",
    configuration_state_id="configuration_state_id",
    configured_properties="configured_properties",
    connection="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    search="search",
)
```

**Parameters:**

- `component_key` (required)
- `property_key` (required)
- `provider` (required)
- `version` (required)
- `configuration_state_id`
- `configured_properties`
- `connection`
- `search`

</details>

<details><summary><code>client.capabilities.providers_retrieve(...)</code></summary>

`GET /api/public/v1/capabilities/providers/`

List capability providers

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.capabilities.providers_retrieve()
```

</details>

## CommunicationRecordsClient

<details><summary><code>client.communication_records.retrieve(...)</code></summary>

`GET /api/public/v1/communication-records/{communication_record_id}/`

Get a communication record

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.communication_records.retrieve(
    communication_record_id='d90b909c-3c08-4c61-ad30-980f30ef7f4d',
    include_recording=True,
)
```

**Parameters:**

- `communication_record_id` (required)
- `include_recording`

</details>

## ConfiguredCapabilitiesClient

<details><summary><code>client.configured_capabilities.list(...)</code></summary>

`GET /api/public/v1/configured-capabilities/`

List configured actions and triggers

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.configured_capabilities.list(
    app_key="app_key",
    component_key="component_key",
    connection="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    include_archived=True,
    kind=[
        "action"
    ],
    limit=1,
    offset=5,
    ordering=[
        "-created_at"
    ],
    provider="provider",
    search="search",
    status=[
        "active"
    ],
    strategy="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    strategy_run="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `app_key`
- `component_key`
- `connection`
- `id`
- `include_archived`
- `kind`
- `limit`
- `offset`
- `ordering`
- `provider`
- `search`
- `status`
- `strategy`
- `strategy_run`

</details>

<details><summary><code>client.configured_capabilities.create(...)</code></summary>

`POST /api/public/v1/configured-capabilities/`

Create a configured action or trigger

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.configured_capabilities.create(
    connection="28223ad1-5890-4a0a-9ac4-1ba341b2406d",
    name="name",
    kind="event",
    app_key="app_key",
    app_name="app_name",
    component_key="component_key",
    component_name="component_name",
    component_version="component_version",
)
```

</details>

<details><summary><code>client.configured_capabilities.retrieve(...)</code></summary>

`GET /api/public/v1/configured-capabilities/{configured_capability_id}/`

Get a configured action or trigger

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.configured_capabilities.retrieve(
    configured_capability_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    include_input_contract=True,
)
```

**Parameters:**

- `configured_capability_id` (required)
- `include_input_contract`

</details>

<details><summary><code>client.configured_capabilities.partial_update(...)</code></summary>

`PATCH /api/public/v1/configured-capabilities/{configured_capability_id}/`

Update a configured action or trigger

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.configured_capabilities.partial_update(
    configured_capability_id='9e87fed6-5634-4f62-b06c-f71f2c14463f',
    name='Incoming support ticket',
)
```

**Parameters:**

- `configured_capability_id` (required)

</details>

<details><summary><code>client.configured_capabilities.deploy_create(...)</code></summary>

`POST /api/public/v1/configured-capabilities/{configured_capability_id}/deploy/`

Deploy a configured action or trigger

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.configured_capabilities.deploy_create(
    configured_capability_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `configured_capability_id` (required)

</details>

## ConnectionsClient

<details><summary><code>client.connections.list(...)</code></summary>

`GET /api/public/v1/connections/`

List connections

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.connections.list(
    environment=[
        "production"
    ],
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    include_archived=True,
    limit=10,
    offset=2,
    ordering=[
        "-created_at"
    ],
    provider=[
        "autotask"
    ],
    search="search",
    status=[
        "active"
    ],
)
```

**Parameters:**

- `environment`
- `id`
- `include_archived`
- `limit`
- `offset`
- `ordering`
- `provider`
- `search`
- `status`

</details>

<details><summary><code>client.connections.create(...)</code></summary>

`POST /api/public/v1/connections/`

Create a provider connection

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.connections.create(
    name="Service desk",
    provider="autotask",
    external_account_id="api@example.com",
    external_app_key="tracking-identifier",
    config={
        "api_root_url": "https://webservices.example.autotask.net/atservicesrest/",
        "api_config": {}
    },
)
```

</details>

<details><summary><code>client.connections.retrieve(...)</code></summary>

`GET /api/public/v1/connections/{connection_id}/`

Get a connection

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.connections.retrieve(
    connection_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `connection_id` (required)

</details>

<details><summary><code>client.connections.secret_update(...)</code></summary>

`PUT /api/public/v1/connections/{connection_id}/secret/`

Set or replace a connection credential

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.connections.secret_update(
    connection_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    secret="secret",
)
```

**Parameters:**

- `connection_id` (required)

</details>

<details><summary><code>client.connections.validate_create(...)</code></summary>

`POST /api/public/v1/connections/{connection_id}/validate/`

Validate a provider connection

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.connections.validate_create(
    connection_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `connection_id` (required)

</details>

## OrganizationClient

<details><summary><code>client.organization.retrieve(...)</code></summary>

`GET /api/public/v1/organization/`

Get your organization

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.organization.retrieve()
```

</details>

## PipedreamClient

<details><summary><code>client.pipedream.accounts_sync_create(...)</code></summary>

`POST /api/public/v1/pipedream/accounts/sync/`

Sync a connected account

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.pipedream.accounts_sync_create(
    account_id="account_id",
    name="name",
    session_id="66cfe747-9df2-424a-aa8a-ed95ae705e26",
)
```

</details>

<details><summary><code>client.pipedream.apps_catalog_retrieve(...)</code></summary>

`GET /api/public/v1/pipedream/apps/catalog/`

List apps you can connect

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.pipedream.apps_catalog_retrieve()
```

</details>

<details><summary><code>client.pipedream.connect_sessions_retrieve(...)</code></summary>

`GET /api/public/v1/pipedream/connect-sessions/{session_id}/`

Check a provider sign-in session

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.pipedream.connect_sessions_retrieve(
    session_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `session_id` (required)

</details>

<details><summary><code>client.pipedream.connect_token_create(...)</code></summary>

`POST /api/public/v1/pipedream/connect-token/`

Create a provider sign-in link

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.pipedream.connect_token_create()
```

</details>

## RecipesClient

<details><summary><code>client.recipes.strategy_recipe_list(...)</code></summary>

`GET /api/public/v1/recipes/`

List recipes

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.recipes.strategy_recipe_list()
```

</details>

<details><summary><code>client.recipes.strategy_recipe_retrieve(...)</code></summary>

`GET /api/public/v1/recipes/{recipe_key}/`

Get a recipe

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.recipes.strategy_recipe_retrieve(
    recipe_key="recipe_key",
)
```

**Parameters:**

- `recipe_key` (required)

</details>

<details><summary><code>client.recipes.create(...)</code></summary>

`POST /api/public/v1/recipes/{recipe_key}/`

Create a draft from a recipe

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.recipes.create(
    recipe_key="recipe_key",
    version=8,
)
```

**Parameters:**

- `recipe_key` (required)

</details>

<details><summary><code>client.recipes.prepare_create(...)</code></summary>

`POST /api/public/v1/recipes/{recipe_key}/prepare/`

Preview a draft from a recipe

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.recipes.prepare_create(
    recipe_key="recipe_key",
    version=8,
)
```

**Parameters:**

- `recipe_key` (required)

</details>

<details><summary><code>client.recipes.slot_options_create(...)</code></summary>

`POST /api/public/v1/recipes/{recipe_key}/slot-options/`

Find compatible resources for a recipe

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.recipes.slot_options_create(
    recipe_key="recipe_key",
    version=9,
    slot="slot",
)
```

**Parameters:**

- `recipe_key` (required)

</details>

## RunGroupsClient

<details><summary><code>client.run_groups.list(...)</code></summary>

`GET /api/public/v1/run-groups/`

List run groups

#### 🔌 Usage

```python
from tremi_sdk import TremiApi
from tremi_sdk.types import RunGroupsListRequestStatus

client = TremiApi(
    token="YOUR_TOKEN",
)
client.run_groups.list(
    limit=25,
    search='contact@example.test',
    metadata='{"source": {"system": "crm"}, "reviewed": false}',
)
```

**Parameters:**

- `created_at_after`
- `created_at_before`
- `limit`
- `metadata`
- `offset`
- `ordering`
- `search`
- `status`

</details>

<details><summary><code>client.run_groups.retrieve(...)</code></summary>

`GET /api/public/v1/run-groups/{group_id}/`

Read a run group

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.run_groups.retrieve(
    group_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `group_id` (required)

</details>

<details><summary><code>client.run_groups.cancel_create(...)</code></summary>

`POST /api/public/v1/run-groups/{group_id}/cancel/`

Cancel eligible runs in a group

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.run_groups.cancel_create(
    group_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `group_id` (required)

</details>

<details><summary><code>client.run_groups.metadata_partial_update(...)</code></summary>

`PATCH /api/public/v1/run-groups/{group_id}/metadata/`

Update run group metadata

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.run_groups.metadata_partial_update(
    group_id='9e87fed6-5634-4f62-b06c-f71f2c14463f',
    metadata={'reviewed': True, 'source': {'record_id': '0012'}},
)
```

**Parameters:**

- `group_id` (required)

</details>

<details><summary><code>client.run_groups.pause_create(...)</code></summary>

`POST /api/public/v1/run-groups/{group_id}/pause/`

Pause eligible runs in a group

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.run_groups.pause_create(
    group_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `group_id` (required)

</details>

<details><summary><code>client.run_groups.resume_create(...)</code></summary>

`POST /api/public/v1/run-groups/{group_id}/resume/`

Resume paused runs in a group

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.run_groups.resume_create(
    group_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `group_id` (required)

</details>

<details><summary><code>client.run_groups.rows_list(...)</code></summary>

`GET /api/public/v1/run-groups/{group_id}/rows/`

List accepted rows in a run group

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.run_groups.rows_list(
    group_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    limit=9,
    offset=4,
)
```

**Parameters:**

- `group_id` (required)
- `limit`
- `offset`

</details>

## RunsClient

<details><summary><code>client.runs.list(...)</code></summary>

`GET /api/public/v1/runs/`

List automation runs

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.runs.list(
    limit=25,
    search='contact@example.test',
    metadata='{"source": {"record_id": "run-001"}}',
    ordering=['-created_at'],
)
```

**Parameters:**

- `automation`
- `group`
- `limit`
- `metadata`
- `offset`
- `ordering`
- `search`
- `status`

</details>

<details><summary><code>client.runs.retrieve(...)</code></summary>

`GET /api/public/v1/runs/{run_id}/`

Get an automation run

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.runs.retrieve(
    run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `run_id` (required)

</details>

<details><summary><code>client.runs.acknowledge_create(...)</code></summary>

`POST /api/public/v1/runs/{run_id}/acknowledge/`

Acknowledge a run review

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.runs.acknowledge_create(
    run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    acknowledgment_revision=3,
)
```

**Parameters:**

- `run_id` (required)

</details>

<details><summary><code>client.runs.actions_list(...)</code></summary>

`GET /api/public/v1/runs/{run_id}/actions/`

List a run's actions

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.runs.actions_list(
    run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    limit=0,
    offset=8,
)
```

**Parameters:**

- `run_id` (required)
- `limit`
- `offset`

</details>

<details><summary><code>client.runs.analysis_retrieve(...)</code></summary>

`GET /api/public/v1/runs/{run_id}/analysis/`

Read a run's analysis

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.runs.analysis_retrieve(
    run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `run_id` (required)

</details>

<details><summary><code>client.runs.analysis_partial_update(...)</code></summary>

`PATCH /api/public/v1/runs/{run_id}/analysis/`

Correct a run's analysis

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.runs.analysis_partial_update(
    run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `run_id` (required)

</details>

<details><summary><code>client.runs.cancel_create(...)</code></summary>

`POST /api/public/v1/runs/{run_id}/cancel/`

Cancel an automation run

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.runs.cancel_create(
    run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `run_id` (required)

</details>

<details><summary><code>client.runs.dispatches_list(...)</code></summary>

`GET /api/public/v1/runs/{run_id}/dispatches/`

List a run's outreach dispatches

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.runs.dispatches_list(
    run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    limit=3,
    offset=1,
)
```

**Parameters:**

- `run_id` (required)
- `limit`
- `offset`

</details>

<details><summary><code>client.runs.dispatches_cancel_create(...)</code></summary>

`POST /api/public/v1/runs/{run_id}/dispatches/{dispatch_id}/cancel/`

Cancel one pending communication

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.runs.dispatches_cancel_create(
    run_id='9e87fed6-5634-4f62-b06c-f71f2c14463f',
    dispatch_id='d90b909c-3c08-4c61-ad30-980f30ef7f4d',
)
```

**Parameters:**

- `dispatch_id` (required)
- `run_id` (required)

</details>

<details><summary><code>client.runs.metadata_partial_update(...)</code></summary>

`PATCH /api/public/v1/runs/{run_id}/metadata/`

Update run metadata

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.runs.metadata_partial_update(
    run_id='9e87fed6-5634-4f62-b06c-f71f2c14463f',
    metadata={'reviewed': True, 'source': {'record_id': '0012'}},
)
```

**Parameters:**

- `run_id` (required)

</details>

<details><summary><code>client.runs.resume_review_create(...)</code></summary>

`POST /api/public/v1/runs/{run_id}/resume-review/`

Resume a run after review

#### 🔌 Usage

```python
from tremi_sdk import TremiApi

client = TremiApi(
    token="YOUR_TOKEN",
)
client.runs.resume_review_create(
    run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    acknowledgment_revision=2,
    analysis_revision=7,
    review_action_id="e05bf396-c1fa-4c58-a867-bf9857f16171",
)
```

**Parameters:**

- `run_id` (required)

</details>

## Resource events

Subscribe with a caller-supplied organization API key. The SDK shares one
socket across listeners on a client. It authenticates again after a temporary
disconnect and signals ready after every successful organization join. Fetch
current state on each ready signal. Events are best-effort invalidations. Use
the REST read scopes and existing object permissions to determine access.
The SDK stops retrying when authentication fails. Replace or reauthorize the
key before subscribing again.

| Minimum key scope | Resources                                                                                                 |
| ----------------- | --------------------------------------------------------------------------------------------------------- |
| Read              | `actions`, `automations`, `communication-records`, `organization`, `run-dispatches`, `run-groups`, `runs` |
| Read/Run/Create   | `automation-configurations`, `configured-capabilities`, `connections`                                     |

Every event has type `resource.changed` and a public resource name. When
present, `id` gives the public identity to use for a REST refetch. When it is
absent, refresh the relevant collection or the resources you already track.
With the current organization-aware event contract, a `run-dispatches` event
gives the public run ID. Refresh that run's dispatch list with
`client.runs.dispatchesList({ run_id: event.id })` in TypeScript or
`client.runs.dispatches_list(run_id=event.id)` in Python when the ID is present.

On versions that expose the organization resource, a Read key can also
receive `organization` events. The ID is the organization ID. Call
`client.organization.retrieve()` when your app needs organization details,
such as at app startup or after an organization event. Await the call in
TypeScript and async Python. Opening an event stream and reconnecting use
WebSocket authentication only.

Reload state you need with the existing SDK methods. In concurrent readers,
discard an older read if a newer notification starts a replacement read.
Treat browser and extension keys as caller-managed secrets. Never embed a
shared organization API key in distributed JavaScript or extension assets.

### Asynchronous client

```python
from tremi_sdk import AsyncTremiApi


async def watch_runs(client: AsyncTremiApi, open_run_id: str) -> None:
  """Refresh the run list and open run without publishing stale responses."""
  list_generation = 0
  run_generation = 0

  async def refresh_list() -> None:
    nonlocal list_generation
    list_generation += 1
    generation = list_generation
    page = await client.runs.list(limit=25)
    if generation == list_generation:
      print(page.results)

  async def refresh_run() -> None:
    nonlocal run_generation
    run_generation += 1
    generation = run_generation
    run = await client.runs.retrieve(run_id=open_run_id)
    if generation == run_generation:
      print(run)

  async def refresh_visible() -> None:
    await refresh_list()
    await refresh_run()

  async with client.events.stream(on_ready=refresh_visible) as events:
    async for event in events:
      if event.resource == "runs":
        await refresh_list()
        if event.id is None or event.id == open_run_id:
          await refresh_run()
```

### Blocking client

```python
from threading import Lock

from tremi_sdk import TremiApi


def watch_runs(client: TremiApi, open_run_id: str) -> None:
  """Refresh the run list and open run without publishing stale responses."""
  lock = Lock()
  list_generation = 0
  run_generation = 0

  def refresh_list() -> None:
    nonlocal list_generation
    with lock:
      list_generation += 1
      generation = list_generation
    page = client.runs.list(limit=25)
    with lock:
      if generation == list_generation:
        print(page.results)

  def refresh_run() -> None:
    nonlocal run_generation
    with lock:
      run_generation += 1
      generation = run_generation
    run = client.runs.retrieve(run_id=open_run_id)
    with lock:
      if generation == run_generation:
        print(run)

  def refresh_visible() -> None:
    refresh_list()
    refresh_run()

  with client.events.stream(on_ready=refresh_visible) as events:
    for event in events:
      if event.resource == "runs":
        refresh_list()
        if event.id is None or event.id == open_run_id:
          refresh_run()
```
