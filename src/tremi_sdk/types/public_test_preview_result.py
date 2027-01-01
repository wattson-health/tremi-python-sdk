from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .communication_channel_enum import CommunicationChannelEnum
from .public_automation_input import PublicAutomationInput
from .test_message_review import TestMessageReview


class PublicTestPreviewResult(BaseModel):
    """A saved step's input contract and optional rendered review.

    :param pursuit_step_key: Stable key to use for a test preview or send.
    :type pursuit_step_key: str
    :param order: One-based position in the saved workflow.
    :type order: int
    :param channel: * `call` - Call * `chat` - Chat * `message` - Message * `email` - Email
    :type channel: CommunicationChannelEnum
    :param inputs: Fields used by this step in declaration order. Private defaults are applied by the server.
    :type inputs: List[PublicAutomationInput]
    :param review: The visible delivery details produced by the Communication bridge., defaults to None
    :type review: TestMessageReview, optional
    """

    pursuit_step_key: str = Field(
        description="Stable key to use for a test preview or send."
    )
    order: int = Field(description="One-based position in the saved workflow.")
    channel: CommunicationChannelEnum = Field(
        description="* `call` - Call * `chat` - Chat * `message` - Message * `email` - Email"
    )
    inputs: List[PublicAutomationInput] = Field(
        description="Fields used by this step in declaration order. Private defaults are applied by the server."
    )
    review: Optional[TestMessageReview] = Field(
        default=None,
        description="The visible delivery details produced by the Communication bridge.",
    )
