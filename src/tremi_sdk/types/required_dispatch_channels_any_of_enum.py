from __future__ import annotations
import typing
from typing import Any

RequiredDispatchChannelsAnyOfEnum = typing.Union[
    typing.Literal["call", "chat", "message", "email"], typing.Any
]
