from __future__ import annotations
import typing
from typing import Any

RunGroupsListRequestStatus = typing.Union[
    typing.Literal[
        "cancelled", "cancelling", "completed", "in_progress", "paused", "pending"
    ],
    typing.Any,
]
