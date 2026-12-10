from __future__ import annotations
import typing
from typing import Any

Status082Enum = typing.Union[
    typing.Literal["draft", "activating", "enabled", "activation_failed", "archived"],
    typing.Any,
]
