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
    """Stop all remaining outreach when a correlated incoming call starts. Only pursuit stop rules may use this condition. Optional ``step_keys`` select earlier Call or Chat attempts that establish the customer, receiving number and Retell account. They do not restrict which remaining channels are stopped.

    :param type: Condition discriminator. Always `call_answered`., defaults to None
    :type type: StrategyIncomingCallReceivedConditionSchemaType, optional
    :param step_keys: Configured outreach steps to which this condition applies., defaults to None
    :type step_keys: List[str], optional
    """

    type: Optional[StrategyIncomingCallReceivedConditionSchemaType] = Field(
        default=None, description="Condition discriminator. Always `call_answered`."
    )
    step_keys: Optional[List[str]] = Field(
        default=None,
        description="Configured outreach steps to which this condition applies.",
    )
