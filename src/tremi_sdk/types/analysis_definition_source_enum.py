from __future__ import annotations
import typing
from typing import Any

AnalysisDefinitionSourceEnum = typing.Union[
    typing.Literal["analysis", "workflow_input", "step_variable", "manual"], typing.Any
]
