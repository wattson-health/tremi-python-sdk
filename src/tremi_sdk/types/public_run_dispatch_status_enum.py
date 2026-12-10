from __future__ import annotations
import typing
from typing import Any

PublicRunDispatchStatusEnum = typing.Union[
    typing.Literal[
        "scheduled",
        "queued",
        "in_progress",
        "paused",
        "completed",
        "failed",
        "cancelled",
        "skipped",
    ],
    typing.Any,
]
