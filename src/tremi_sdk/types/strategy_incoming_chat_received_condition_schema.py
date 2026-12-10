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
    """Stop outreach when the same contact starts a separate incoming chat. Only pursuit stop rules may use this condition. ``step_keys`` restricts the earlier outbound Chat attempts that establish contact; it never attributes incoming analysis to an authored outbound step. Empty means any Chat attempt.

    :param type: Condition discriminator. Always `call_answered`., defaults to None
    :type type: StrategyIncomingChatReceivedConditionSchemaType, optional
    :param step_keys: Configured outreach steps to which this condition applies., defaults to None
    :type step_keys: List[str], optional
    """

    type: Optional[StrategyIncomingChatReceivedConditionSchemaType] = Field(
        default=None, description="Condition discriminator. Always `call_answered`."
    )
    step_keys: Optional[List[str]] = Field(
        default=None,
        description="Configured outreach steps to which this condition applies.",
    )
