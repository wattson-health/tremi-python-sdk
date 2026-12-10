from __future__ import annotations
import typing
from typing import Any

PublicConnectionStatusEnum = typing.Union[
    typing.Literal["pending", "active", "error", "disabled", "archived"], typing.Any
]
