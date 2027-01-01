from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .communication_case_channel_enum import CommunicationCaseChannelEnum
from .edit_c69enum import EditC69Enum


class CommunicationIntent(BaseModel):
    """Describe the exact scope of a channel-specific edit.

    :param goal: User's desired outcome for this operation.
    :type goal: str
    :param channel: * `call` - call * `ai_chat` - ai_chat * `email` - email * `sms` - sms
    :type channel: CommunicationCaseChannelEnum
    :param edit: * `add` - add * `refine` - refine * `replace` - replace, defaults to None
    :type edit: EditC69Enum, optional
    :param instruction_only: Keep an existing instruction-only call free of findings., defaults to None
    :type instruction_only: bool, optional
    """

    goal: str = Field(description="User's desired outcome for this operation.")
    channel: CommunicationCaseChannelEnum = Field(
        description="* `call` - call * `ai_chat` - ai_chat * `email` - email * `sms` - sms"
    )
    edit: Optional[EditC69Enum] = Field(
        default=None,
        description="* `add` - add * `refine` - refine * `replace` - replace",
    )
    instruction_only: Optional[bool] = Field(
        default=None,
        description="Keep an existing instruction-only call free of findings.",
    )
