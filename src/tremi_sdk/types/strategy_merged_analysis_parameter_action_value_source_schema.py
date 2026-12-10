from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

StrategyMergedAnalysisParameterActionValueSourceSchemaType = typing.Union[
    typing.Literal["merged_analysis_parameter"], typing.Any
]


class StrategyMergedAnalysisParameterActionValueSourceSchema(BaseModel):
    """Read one saved workflow value from the acknowledged merged snapshot.

    :param type: Discriminator that selects which fields apply to this definition., defaults to None
    :type type: StrategyMergedAnalysisParameterActionValueSourceSchemaType, optional
    :param parameter_key: Configured identifier of the analysis field to read.
    :type parameter_key: str
    """

    type: Optional[StrategyMergedAnalysisParameterActionValueSourceSchemaType] = Field(
        default=None,
        description="Discriminator that selects which fields apply to this definition.",
    )
    parameter_key: str = Field(
        description="Configured identifier of the analysis field to read."
    )
