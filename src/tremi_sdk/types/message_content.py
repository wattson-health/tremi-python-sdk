from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class MessageContent(BaseModel):
    """The rendered SMS body persisted for this attempt.

    :param body: Text body delivered or prepared for this message.
    :type body: str
    """

    body: str = Field(description="Text body delivered or prepared for this message.")
