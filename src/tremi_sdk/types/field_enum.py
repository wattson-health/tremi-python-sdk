from __future__ import annotations
import typing
from typing import Any

FieldEnum = typing.Union[
    typing.Literal[
        "execution_depth",
        "linking_limit",
        "is_last_workflow",
        "agent_name",
        "knowledge_base",
        "transfer_phone_number",
        "user_responded",
        "call_answered",
        "reached_voicemail",
        "chat_ended",
        "outreach_stopped_by_inbound",
        "replacement_workflow_started",
    ],
    typing.Any,
]
