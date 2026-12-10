from __future__ import annotations
import typing
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .strategy_prompt_objective_schema import StrategyPromptObjectiveSchema
from .draft_retell_objective import DraftRetellObjective
from .strategy_number_agent_objective_schema import StrategyNumberAgentObjectiveSchema

DraftPerChannelObjectiveType = typing.Union[typing.Literal["per_channel"], typing.Any]


# fernMode variant type for a shared-component member of DraftPerChannelObjectiveCall
class DraftPerChannelObjectiveCall_Prompt(StrategyPromptObjectiveSchema):
    pass


# fernMode variant type for a shared-component member of DraftPerChannelObjectiveCall
class DraftPerChannelObjectiveCall_RetellAgent(DraftRetellObjective):
    pass


# fernMode variant type for a shared-component member of DraftPerChannelObjectiveCall
class DraftPerChannelObjectiveCall_NumberAgent(StrategyNumberAgentObjectiveSchema):
    pass


# Union type for DraftPerChannelObjectiveCall
# Pydantic will attempt to validate against each type in order
DraftPerChannelObjectiveCall = Union[
    StrategyPromptObjectiveSchema,
    DraftRetellObjective,
    StrategyNumberAgentObjectiveSchema,
]
# TypeAdapter for runtime validation of DraftPerChannelObjectiveCall
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftPerChannelObjectiveCall_adapter = TypeAdapter(DraftPerChannelObjectiveCall)


# fernMode variant type for a shared-component member of DraftPerChannelObjectiveChat
class DraftPerChannelObjectiveChat_Prompt(StrategyPromptObjectiveSchema):
    pass


# fernMode variant type for a shared-component member of DraftPerChannelObjectiveChat
class DraftPerChannelObjectiveChat_RetellAgent(DraftRetellObjective):
    pass


# fernMode variant type for a shared-component member of DraftPerChannelObjectiveChat
class DraftPerChannelObjectiveChat_NumberAgent(StrategyNumberAgentObjectiveSchema):
    pass


# Union type for DraftPerChannelObjectiveChat
# Pydantic will attempt to validate against each type in order
DraftPerChannelObjectiveChat = Union[
    StrategyPromptObjectiveSchema,
    DraftRetellObjective,
    StrategyNumberAgentObjectiveSchema,
]
# TypeAdapter for runtime validation of DraftPerChannelObjectiveChat
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftPerChannelObjectiveChat_adapter = TypeAdapter(DraftPerChannelObjectiveChat)


class DraftPerChannelObjective(BaseModel):
    """Keep Call and Chat setup independent.

    :param type: Discriminator that selects which fields apply to this definition., defaults to None
    :type type: DraftPerChannelObjectiveType, optional
    :param call: Configuration used when the automation places or receives a phone call., defaults to None
    :type call: DraftPerChannelObjectiveCall, optional
    :param chat: Configuration used for an AI text conversation., defaults to None
    :type chat: DraftPerChannelObjectiveChat, optional
    """

    type: Optional[DraftPerChannelObjectiveType] = Field(
        default=None,
        description="Discriminator that selects which fields apply to this definition.",
    )
    call: Optional[DraftPerChannelObjectiveCall] = Field(
        default=None,
        description="Configuration used when the automation places or receives a phone call.",
    )
    chat: Optional[DraftPerChannelObjectiveChat] = Field(
        default=None, description="Configuration used for an AI text conversation."
    )
