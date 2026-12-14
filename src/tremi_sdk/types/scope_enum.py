from __future__ import annotations
import typing
from typing import Any

ScopeEnum = typing.Union[
    typing.Literal["read", "read_run", "read_run_create"], typing.Any
]
