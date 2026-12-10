from __future__ import annotations
import typing
from typing import Any

PursuitStatusEnum = typing.Union[
    typing.Literal[
        "pending", "active", "stopping", "stopped", "exhausted", "cancelled", "failed"
    ],
    typing.Any,
]
