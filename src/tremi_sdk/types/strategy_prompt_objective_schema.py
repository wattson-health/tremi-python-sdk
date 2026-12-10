from __future__ import annotations
import typing
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .strategy_string_post_call_analysis_variable_schema import (
    StrategyStringPostCallAnalysisVariableSchema,
)
from .strategy_enum_post_call_analysis_variable_schema import (
    StrategyEnumPostCallAnalysisVariableSchema,
)
from .strategy_boolean_post_call_analysis_variable_schema import (
    StrategyBooleanPostCallAnalysisVariableSchema,
)
from .strategy_number_post_call_analysis_variable_schema import (
    StrategyNumberPostCallAnalysisVariableSchema,
)

StrategyPromptObjectiveSchemaType = typing.Union[typing.Literal["prompt"], typing.Any]


# fernMode variant type for a shared-component member of StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem
class StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem_String(
    StrategyStringPostCallAnalysisVariableSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem
class StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem_Enum(
    StrategyEnumPostCallAnalysisVariableSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem
class StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem_Boolean(
    StrategyBooleanPostCallAnalysisVariableSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem
class StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem_Number(
    StrategyNumberPostCallAnalysisVariableSchema
):
    pass


# Union type for StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem
# Pydantic will attempt to validate against each type in order
StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem = Union[
    StrategyStringPostCallAnalysisVariableSchema,
    StrategyEnumPostCallAnalysisVariableSchema,
    StrategyBooleanPostCallAnalysisVariableSchema,
    StrategyNumberPostCallAnalysisVariableSchema,
]
# TypeAdapter for runtime validation of StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem_adapter = TypeAdapter(
    StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem
)


class StrategyPromptObjectiveSchema(BaseModel):
    """Describe an objective using a complete, interpolatable prompt. This variant is intended for Tremi's configurable base Retell agent. Tokens reference declared inputs, channel step variables, or the reserved ``wattson_system_workflow_detail_url`` supplied at dispatch time. Fields: type: Discriminator identifying a prompt-backed objective. prompt: Full objective prompt supplied to the agent at runtime. voicemail_prompt: Optional call-only instructions, rendered per managed call. Blank text preserves the existing agent behavior. post_call_analysis_variables: Managed extraction definitions for Calls and Chats. The legacy wire name is retained for compatibility.

    :param type: Discriminator identifying a prompt-backed objective., defaults to None
    :type type: StrategyPromptObjectiveSchemaType, optional
    :param prompt: Instructions used to guide the agent or obtain a value., defaults to None
    :type prompt: str, optional
    :param voicemail_prompt: Instructions used when a voice call reaches voicemail., defaults to None
    :type voicemail_prompt: str, optional
    :param post_call_analysis_variables: Fields the agent should capture from the conversation for analysis., defaults to None
    :type post_call_analysis_variables: List[StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem], optional
    """

    type: Optional[StrategyPromptObjectiveSchemaType] = Field(
        default=None, description="Discriminator identifying a prompt-backed objective."
    )
    prompt: Optional[str] = Field(
        default=None,
        description="Instructions used to guide the agent or obtain a value.",
    )
    voicemail_prompt: Optional[str] = Field(
        default=None,
        description="Instructions used when a voice call reaches voicemail.",
    )
    post_call_analysis_variables: Optional[
        List[StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem]
    ] = Field(
        default=None,
        description="Fields the agent should capture from the conversation for analysis.",
    )
