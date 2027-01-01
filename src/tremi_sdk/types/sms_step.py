from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .new_input import NewInput

SmsStepChannel = typing.Union[typing.Literal["sms"], typing.Any]


class SmsStep(BaseModel):
    """Editable text for one SMS step.

    :param channel: SMS channel.
    :type channel: SmsStepChannel
    :param body: Reusable message body.
    :type body: str
    :param inputs: Additional approved placeholders.
    :type inputs: List[NewInput]
    """

    channel: SmsStepChannel = Field(default="sms", description="SMS channel.")
    body: str = Field(description="Reusable message body.")
    inputs: List[NewInput] = Field(description="Additional approved placeholders.")
