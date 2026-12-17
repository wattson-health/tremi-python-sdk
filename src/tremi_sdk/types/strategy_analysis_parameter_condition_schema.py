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
    """Compare a named scalar finding from an exact Call or Chat step. Missing evidence never matches. Use ``inbound_conversation`` as the step key to select this run's own incoming Call or Chat. Missing fields never match, including negative comparisons. Exact equality keeps booleans, text and numbers distinct. ``comparison_mode`` optionally recognizes explicit Boolean-like text aliases. Truthiness operators do not take a comparison value.

    :param type: Discriminator that selects which fields apply to this definition., defaults to None
    :type type: StrategyAnalysisParameterConditionSchemaType, optional
    :param step_key: One Call or Chat step key. Use inbound_conversation for the conversation that started this run.
    :type step_key: str
    :param parameter_key: Exact key of a caller-defined scalar analysis finding from the selected Call or Chat step. To verify human participation, choose an explicit finding such as human_participated. Missing evidence matches neither positive nor negative conditions.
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
        description="One Call or Chat step key. Use inbound_conversation for the conversation that started this run."
    )
    parameter_key: str = Field(
        description="Exact key of a caller-defined scalar analysis finding from the selected Call or Chat step. To verify human participation, choose an explicit finding such as human_participated. Missing evidence matches neither positive nor negative conditions."
    )
    operator: Optional[StrategyAnalysisParameterConditionSchemaOperatorEnum] = Field(
        default=None
    )
    value: Optional[Any] = Field(default=None)
    comparison_mode: Optional[ComparisonModeEnum] = Field(default=None)
