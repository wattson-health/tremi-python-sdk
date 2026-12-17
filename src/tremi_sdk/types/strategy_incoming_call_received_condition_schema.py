from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

StrategyIncomingCallReceivedConditionSchemaType = typing.Union[
    typing.Literal["incoming_call_received"], typing.Any
]


class StrategyIncomingCallReceivedConditionSchema(BaseModel):
    """Stop pursuit on a correlated incoming Call after eligible Call, Chat or SMS outreach. Only pursuit stop rules may use this condition. Optional ``step_keys`` select earlier Call, Chat or message steps that establish the matching number pair. All remaining outreach channels then stop independently of the selected filter.

    :param type: Condition discriminator. Always `incoming_call_received`., defaults to None
    :type type: StrategyIncomingCallReceivedConditionSchemaType, optional
    :param step_keys: Optional earlier Call, Chat or message step keys that establish prior outreach on the matching number pair., defaults to None
    :type step_keys: List[str], optional
    """

    type: Optional[StrategyIncomingCallReceivedConditionSchemaType] = Field(
        default=None,
        description="Condition discriminator. Always `incoming_call_received`.",
    )
    step_keys: Optional[List[str]] = Field(
        default=None,
        description="Optional earlier Call, Chat or message step keys that establish prior outreach on the matching number pair.",
    )
