from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .communication_channel_enum import CommunicationChannelEnum


class PublishedStep(BaseModel):
    """Identify one saved communication without disclosing its configuration.

    :param pursuit_step_key: Stable key to use for a test preview or send.
    :type pursuit_step_key: str
    :param order: One-based position in the saved workflow.
    :type order: int
    :param channel: * `call` - Call * `chat` - Chat * `message` - Message * `email` - Email
    :type channel: CommunicationChannelEnum
    """

    pursuit_step_key: str = Field(
        description="Stable key to use for a test preview or send."
    )
    order: int = Field(description="One-based position in the saved workflow.")
    channel: CommunicationChannelEnum = Field(
        description="* `call` - Call * `chat` - Chat * `message` - Message * `email` - Email"
    )
