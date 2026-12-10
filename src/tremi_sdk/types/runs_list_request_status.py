from __future__ import annotations
import typing
from typing import Any

RunsListRequestStatus = typing.Union[
    typing.Literal[
        "active",
        "cancelled",
        "cancelling",
        "completed",
        "expired",
        "failed",
        "pending",
        "unsatisfied",
    ],
    typing.Any,
]
