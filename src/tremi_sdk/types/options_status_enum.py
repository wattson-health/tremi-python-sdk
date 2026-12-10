from __future__ import annotations
import typing
from typing import Any

OptionsStatusEnum = typing.Union[
    typing.Literal[
        "not_applicable", "resolved", "requires_configuration", "unavailable"
    ],
    typing.Any,
]
