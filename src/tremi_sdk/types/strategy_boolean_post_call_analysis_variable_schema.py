from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

StrategyBooleanPostCallAnalysisVariableSchemaType = typing.Union[
    typing.Literal["boolean"], typing.Any
]


class StrategyBooleanPostCallAnalysisVariableSchema(BaseModel):
    """Extract a boolean from a managed Retell call.

    :param name: Display name used to identify the selected resource to a person.
    :type name: str
    :param description: Human-readable explanation displayed with this resource in the catalog or dashboard.
    :type description: str
    :param required: Whether the user must supply this input or property to finish setup or execution., defaults to None
    :type required: bool, optional
    :param conditional_prompt: Instruction applied when the field's configured condition matches., defaults to None
    :type conditional_prompt: str, optional
    :param type: Discriminator that selects which fields apply to this definition., defaults to None
    :type type: StrategyBooleanPostCallAnalysisVariableSchemaType, optional
    """

    name: str = Field(
        description="Display name used to identify the selected resource to a person."
    )
    description: str = Field(
        description="Human-readable explanation displayed with this resource in the catalog or dashboard."
    )
    required: Optional[bool] = Field(
        default=None,
        description="Whether the user must supply this input or property to finish setup or execution.",
    )
    conditional_prompt: Optional[str] = Field(
        default=None,
        description="Instruction applied when the field's configured condition matches.",
    )
    type: Optional[StrategyBooleanPostCallAnalysisVariableSchemaType] = Field(
        default=None,
        description="Discriminator that selects which fields apply to this definition.",
    )
