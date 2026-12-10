from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .strategy_analysis_parameter_condition_schema_operator_enum import (
    StrategyAnalysisParameterConditionSchemaOperatorEnum,
)
from .comparison_mode_enum import ComparisonModeEnum

StrategyAnalysisParameterConditionSchemaType = typing.Union[
    typing.Literal["analysis_parameter"], typing.Any
]


class StrategyAnalysisParameterConditionSchema(BaseModel):
    """Compare one scalar result from a terminal Call or Chat attempt. The exact parameter key is provider-owned. Missing fields never match, including negative comparisons; booleans remain distinct from text/numbers. ``comparison_mode`` optionally recognizes explicit Boolean-like text aliases. Truthiness operators do not take a comparison value.

    :param type: Discriminator that selects which fields apply to this definition., defaults to None
    :type type: StrategyAnalysisParameterConditionSchemaType, optional
    :param step_key: Stable key for the outreach step that owns this attempt or rule.
    :type step_key: str
    :param parameter_key: Configured identifier of the analysis field to read.
    :type parameter_key: str
    :param operator: operator, defaults to None
    :type operator: StrategyAnalysisParameterConditionSchemaOperatorEnum, optional
    :param value: value, defaults to None
    :type value: Any, optional
    :param comparison_mode: comparison_mode, defaults to None
    :type comparison_mode: ComparisonModeEnum, optional
    """

    type: Optional[StrategyAnalysisParameterConditionSchemaType] = Field(
        default=None,
        description="Discriminator that selects which fields apply to this definition.",
    )
    step_key: str = Field(
        description="Stable key for the outreach step that owns this attempt or rule."
    )
    parameter_key: str = Field(
        description="Configured identifier of the analysis field to read."
    )
    operator: Optional[StrategyAnalysisParameterConditionSchemaOperatorEnum] = Field(
        default=None
    )
    value: Optional[Any] = Field(default=None)
    comparison_mode: Optional[ComparisonModeEnum] = Field(default=None)
