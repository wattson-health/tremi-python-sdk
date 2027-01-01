from __future__ import annotations
import typing
from typing import Any

Kind3f9Enum = typing.Union[
    typing.Literal[
        "send_sms",
        "send_email",
        "flag_for_review",
        "run_workflow",
        "capability",
        "http_request",
    ],
    typing.Any,
]
