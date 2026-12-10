from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .strategy_managed_agent_override_schema import StrategyManagedAgentOverrideSchema


class StrategyManagedAgentOverridesSchema(BaseModel):
    """Independent managed routing for Calls and Chats, including shared prompts.

    :param call: Configuration used when the automation places or receives a phone call., defaults to None
    :type call: StrategyManagedAgentOverrideSchema, optional
    :param chat: Configuration used for an AI text conversation., defaults to None
    :type chat: StrategyManagedAgentOverrideSchema, optional
    """

    call: Optional[StrategyManagedAgentOverrideSchema] = Field(
        default=None,
        description="Configuration used when the automation places or receives a phone call.",
    )
    chat: Optional[StrategyManagedAgentOverrideSchema] = Field(
        default=None, description="Configuration used for an AI text conversation."
    )
