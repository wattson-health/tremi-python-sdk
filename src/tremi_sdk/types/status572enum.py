from __future__ import annotations
import typing
from typing import Any

Status572Enum = typing.Union[
    typing.Literal[
        "pending",
        "active",
        "completed",
        "unsatisfied",
        "cancelling",
        "cancelled",
        "failed",
        "expired",
    ],
    typing.Any,
]
