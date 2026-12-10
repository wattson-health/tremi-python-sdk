from __future__ import annotations
import typing
from typing import Any

StrategyWeekdayEnum = typing.Union[
    typing.Literal[
        "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"
    ],
    typing.Any,
]
