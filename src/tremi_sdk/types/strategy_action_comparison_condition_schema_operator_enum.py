from __future__ import annotations
import typing
from typing import Any

StrategyActionComparisonConditionSchemaOperatorEnum = typing.Union[
    typing.Literal[
        "equals",
        "not_equals",
        "greater_than",
        "greater_than_or_equal",
        "less_than",
        "less_than_or_equal",
    ],
    typing.Any,
]
