from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

StrategyIncomingChatReceivedConditionSchemaType = typing.Union[
    typing.Literal["incoming_chat_received"], typing.Any
]


class StrategyIncomingChatReceivedConditionSchema(BaseModel):
    """Stop pursuit on a correlated incoming Chat after eligible Chat or SMS outreach. Only pursuit stop rules may use this condition. Filter by earlier Chat or message step keys. An empty list checks all eligible attempts. The incoming Chat must use the same organization and customer number pair.

    :param type: Condition discriminator. Always `incoming_chat_received`., defaults to None
    :type type: StrategyIncomingChatReceivedConditionSchemaType, optional
    :param step_keys: Optional earlier Chat or message step keys that establish prior outreach on the matching number pair., defaults to None
    :type step_keys: List[str], optional
    """

    type: Optional[StrategyIncomingChatReceivedConditionSchemaType] = Field(
        default=None,
        description="Condition discriminator. Always `incoming_chat_received`.",
    )
    step_keys: Optional[List[str]] = Field(
        default=None,
        description="Optional earlier Chat or message step keys that establish prior outreach on the matching number pair.",
    )
