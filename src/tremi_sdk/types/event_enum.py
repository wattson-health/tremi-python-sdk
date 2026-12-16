from __future__ import annotations
import typing
from typing import Any

EventEnum = typing.Union[
    typing.Literal[
        "call_started",
        "call_ended",
        "call_analyzed",
        "chat_started",
        "chat_ended",
        "chat_analyzed",
    ],
    typing.Any,
]
