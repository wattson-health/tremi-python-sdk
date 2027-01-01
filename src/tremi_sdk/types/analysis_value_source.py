from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

AnalysisValueSourceType = typing.Union[typing.Literal["analysis_parameter"], typing.Any]


class AnalysisValueSource(BaseModel):
    """Use one finding belonging to an exact conversation step.

    :param type: Read a finding from a conversation.
    :type type: AnalysisValueSourceType
    :param step_key: Native conversation step key.
    :type step_key: str
    :param parameter_key: Finding key within that step.
    :type parameter_key: str
    """

    type: AnalysisValueSourceType = Field(
        default="analysis_parameter", description="Read a finding from a conversation."
    )
    step_key: str = Field(description="Native conversation step key.")
    parameter_key: str = Field(description="Finding key within that step.")
