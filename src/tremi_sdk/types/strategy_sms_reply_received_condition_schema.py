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
    """Stop pursuit after a correlated reply to successful earlier SMS outreach. Use this in pursuit stop. The sender account and number pair must match.

    :param type: Condition discriminator. Always `sms_reply_received`., defaults to None
    :type type: StrategySmsReplyReceivedConditionSchemaType, optional
    :param step_keys: Configured outreach steps to which this condition applies., defaults to None
    :type step_keys: List[str], optional
    """

    type: Optional[StrategySmsReplyReceivedConditionSchemaType] = Field(
        default=None,
        description="Condition discriminator. Always `sms_reply_received`.",
    )
    step_keys: Optional[List[str]] = Field(
        default=None,
        description="Configured outreach steps to which this condition applies.",
    )
