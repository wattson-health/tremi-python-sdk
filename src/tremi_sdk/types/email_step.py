from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .new_input import NewInput

EmailStepChannel = typing.Union[typing.Literal["email"], typing.Any]


class EmailStep(BaseModel):
    """Editable subject and text for one email step.

    :param channel: Email channel.
    :type channel: EmailStepChannel
    :param subject: Reusable subject.
    :type subject: str
    :param body: Reusable message body.
    :type body: str
    :param inputs: Additional approved placeholders.
    :type inputs: List[NewInput]
    """

    channel: EmailStepChannel = Field(default="email", description="Email channel.")
    subject: str = Field(description="Reusable subject.")
    body: str = Field(description="Reusable message body.")
    inputs: List[NewInput] = Field(description="Additional approved placeholders.")
