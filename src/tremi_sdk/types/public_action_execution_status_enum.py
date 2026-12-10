from __future__ import annotations
import typing
from typing import Any

PublicActionExecutionStatusEnum = typing.Union[
    typing.Literal[
        "pending",
        "awaiting_review",
        "processing",
        "retry_scheduled",
        "blocked",
        "credit_held",
        "succeeded",
        "skipped",
        "exhausted",
        "cancelled",
    ],
    typing.Any,
]
