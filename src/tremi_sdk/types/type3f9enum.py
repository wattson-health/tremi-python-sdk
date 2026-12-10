from __future__ import annotations
import typing
from typing import Any

Type3f9Enum = typing.Union[
    typing.Literal[
        "capability",
        "send_email",
        "send_sms",
        "run_workflow",
        "flag_for_review",
        "http_request",
    ],
    typing.Any,
]
