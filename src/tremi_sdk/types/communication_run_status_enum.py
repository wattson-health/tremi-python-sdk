from __future__ import annotations
import typing
from typing import Any

CommunicationRunStatusEnum = typing.Union[
    typing.Literal[
        "pending", "in_progress", "paused", "cancelling", "cancelled", "completed"
    ],
    typing.Any,
]
