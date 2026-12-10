from __future__ import annotations
import typing
from typing import Any

ValueTypeEnum = typing.Union[
    typing.Literal["string", "number", "boolean", "json"], typing.Any
]
