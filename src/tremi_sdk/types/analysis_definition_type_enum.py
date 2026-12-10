from __future__ import annotations
import typing
from typing import Any

AnalysisDefinitionTypeEnum = typing.Union[
    typing.Literal["string", "number", "boolean", "enum", "json", "unknown"], typing.Any
]
