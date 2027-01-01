from __future__ import annotations
import typing
from typing import Any

UnresolvedSlotStateEnum = typing.Union[
    typing.Literal[
        "preserved", "unmatched", "ambiguous", "invalid", "missing", "unavailable"
    ],
    typing.Any,
]
