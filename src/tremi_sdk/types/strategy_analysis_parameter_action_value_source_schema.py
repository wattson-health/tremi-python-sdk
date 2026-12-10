from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

StrategyAnalysisParameterActionValueSourceSchemaType = typing.Union[
    typing.Literal["analysis_parameter"], typing.Any
]


class StrategyAnalysisParameterActionValueSourceSchema(BaseModel):
    """Read a corrected field from the latest analyzed conversation of a step.

    :param type: Discriminator that selects which fields apply to this definition., defaults to None
    :type type: StrategyAnalysisParameterActionValueSourceSchemaType, optional
    :param step_key: Stable key for the outreach step that owns this attempt or rule.
    :type step_key: str
    :param parameter_key: Configured identifier of the analysis field to read.
    :type parameter_key: str
    """

    type: Optional[StrategyAnalysisParameterActionValueSourceSchemaType] = Field(
        default=None,
        description="Discriminator that selects which fields apply to this definition.",
    )
    step_key: str = Field(
        description="Stable key for the outreach step that owns this attempt or rule."
    )
    parameter_key: str = Field(
        description="Configured identifier of the analysis field to read."
    )
