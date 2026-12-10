from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

StrategySmsReplyReceivedConditionSchemaType = typing.Union[
    typing.Literal["sms_reply_received"], typing.Any
]


class StrategySmsReplyReceivedConditionSchema(BaseModel):
    """Stop outreach when Tremi observes a reply to an applicable outbound SMS.

    :param type: Condition discriminator. Always `call_answered`., defaults to None
    :type type: StrategySmsReplyReceivedConditionSchemaType, optional
    :param step_keys: Configured outreach steps to which this condition applies., defaults to None
    :type step_keys: List[str], optional
    """

    type: Optional[StrategySmsReplyReceivedConditionSchemaType] = Field(
        default=None, description="Condition discriminator. Always `call_answered`."
    )
    step_keys: Optional[List[str]] = Field(
        default=None,
        description="Configured outreach steps to which this condition applies.",
    )
