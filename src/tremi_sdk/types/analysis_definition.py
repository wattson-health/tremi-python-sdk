from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .analysis_definition_type_enum import AnalysisDefinitionTypeEnum
from .analysis_definition_source_enum import AnalysisDefinitionSourceEnum


class AnalysisDefinition(BaseModel):
    """Value constraints and ownership, including locally authored JSON fields.

    :param name: Display name used to identify the selected resource to a person.
    :type name: str
    :param type: * `string` - string * `number` - number * `boolean` - boolean * `enum` - enum * `json` - json * `unknown` - unknown
    :type type: AnalysisDefinitionTypeEnum
    :param source: * `analysis` - analysis * `workflow_input` - workflow_input * `step_variable` - step_variable * `manual` - manual, defaults to None
    :type source: AnalysisDefinitionSourceEnum, optional
    :param description: Human-readable explanation displayed with this resource in the catalog or dashboard., defaults to None
    :type description: str, optional
    :param required: Whether the user must supply this input or property to finish setup or execution., defaults to None
    :type required: bool, optional
    :param choices: Allowed values when the field or input uses a fixed set of options., defaults to None
    :type choices: List[str], optional
    :param examples: Representative values that illustrate the field's expected input., defaults to None
    :type examples: List[str], optional
    :param conditional_prompt: Instruction applied when the field's configured condition matches., defaults to None
    :type conditional_prompt: str, optional
    """

    name: str = Field(
        description="Display name used to identify the selected resource to a person."
    )
    type: AnalysisDefinitionTypeEnum = Field(
        description="* `string` - string * `number` - number * `boolean` - boolean * `enum` - enum * `json` - json * `unknown` - unknown"
    )
    source: Optional[AnalysisDefinitionSourceEnum] = Field(
        default=None,
        description="* `analysis` - analysis * `workflow_input` - workflow_input * `step_variable` - step_variable * `manual` - manual",
    )
    description: Optional[str] = Field(
        default=None,
        description="Human-readable explanation displayed with this resource in the catalog or dashboard.",
    )
    required: Optional[bool] = Field(
        default=None,
        description="Whether the user must supply this input or property to finish setup or execution.",
    )
    choices: Optional[List[str]] = Field(
        default=None,
        description="Allowed values when the field or input uses a fixed set of options.",
    )
    examples: Optional[List[str]] = Field(
        default=None,
        description="Representative values that illustrate the field's expected input.",
    )
    conditional_prompt: Optional[str] = Field(
        default=None,
        description="Instruction applied when the field's configured condition matches.",
    )
