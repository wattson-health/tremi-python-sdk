from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .communication_record_status_enum import CommunicationRecordStatusEnum
from .communication_channel_enum import CommunicationChannelEnum
from .direction_enum import DirectionEnum
from .communication_record_content import (
    CommunicationRecordContent,
    CommunicationRecordContent_adapter,
)
from .transcript_content import TranscriptContent
from .message_content import MessageContent
from .email_content import EmailContent


class PublicCommunicationRecord(BaseModel):
    """Return the exact record while exposing only captured communication content.

    :param attempt_number: One-based number of this communication attempt within its dispatch.
    :type attempt_number: int
    :param status: * `throttled` - Throttled * `in_progress` - In Progress * `completed` - Completed * `failed` - Failed
    :type status: CommunicationRecordStatusEnum
    :param created_at: Time Tremi first saved this record.
    :type created_at: str
    :param started_at: Time execution actually began, when work has started.
    :type started_at: str
    :param finished_at: Time execution of this attempt ended, when recorded.
    :type finished_at: str
    :param communication_record_id: UUID of this individual communication attempt. Use it to read the transcript or message content for that attempt.
    :type communication_record_id: str
    :param communication_record_url: Point to this attempt even when a later retry exists., defaults to None
    :type communication_record_url: str, optional
    :param channel: * `call` - Call * `chat` - Chat * `message` - Message * `email` - Email
    :type channel: CommunicationChannelEnum
    :param direction: * `inbound` - Inbound * `outbound` - Outbound
    :type direction: DirectionEnum
    :param content: Captured content for this individual attempt. Calls and chats include a transcript, messages include the SMS body, and emails include the subject and available text and HTML bodies. Null when no content has been captured., defaults to None
    :type content: CommunicationRecordContent, optional
    """

    attempt_number: int = Field(
        description="One-based number of this communication attempt within its dispatch."
    )
    status: CommunicationRecordStatusEnum = Field(
        description="* `throttled` - Throttled * `in_progress` - In Progress * `completed` - Completed * `failed` - Failed"
    )
    created_at: str = Field(description="Time Tremi first saved this record.")
    started_at: Optional[str] = Field(
        description="Time execution actually began, when work has started."
    )
    finished_at: Optional[str] = Field(
        description="Time execution of this attempt ended, when recorded."
    )
    communication_record_id: str = Field(
        description="UUID of this individual communication attempt. Use it to read the transcript or message content for that attempt."
    )
    communication_record_url: Optional[str] = Field(
        default=None,
        description="Point to this attempt even when a later retry exists.",
    )
    channel: CommunicationChannelEnum = Field(
        description="* `call` - Call * `chat` - Chat * `message` - Message * `email` - Email"
    )
    direction: DirectionEnum = Field(
        description="* `inbound` - Inbound * `outbound` - Outbound"
    )
    content: Optional[CommunicationRecordContent] = Field(
        default=None,
        description="Captured content for this individual attempt. Calls and chats include a transcript, messages include the SMS body, and emails include the subject and available text and HTML bodies. Null when no content has been captured.",
    )
