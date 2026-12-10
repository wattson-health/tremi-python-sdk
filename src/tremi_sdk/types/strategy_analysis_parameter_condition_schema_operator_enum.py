from __future__ import annotations
import typing
from typing import Any

StrategyAnalysisParameterConditionSchemaOperatorEnum = typing.Union[
    typing.Literal[
        "is_truthy",
        "is_falsy",
        "equals",
        "not_equals",
        "greater_than",
        "greater_than_or_equal",
        "less_than",
        "less_than_or_equal",
    ],
    typing.Any,
]
