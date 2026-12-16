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
from .conversation_provider import ConversationProvider
from .conversation_outcomes import ConversationOutcomes
from .communication_delivery import CommunicationDelivery
from .communication_analysis_reference import CommunicationAnalysisReference


class PublicCommunicationRecord(BaseModel):
    """Present only captured evidence from the exact organization-owned attempt.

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
    :param content: Permitted evidence for this attempt. Calls and chats can return structured dialogue, and calls can return a recording on request. Messages and emails retain their rendered bodies. Null when no permitted evidence is available., defaults to None
    :type content: CommunicationRecordContent, optional
    :param provider: Selected lifecycle and analysis observations from this attempt's Call or Chat provider. Null for other channels or when no owned artifact is available., defaults to None
    :type provider: ConversationProvider, optional
    :param outcomes: Tremi's automation outcomes for this exact Call or Chat attempt. Null when no applicable artifact is available., defaults to None
    :type outcomes: ConversationOutcomes, optional
    :param delivery: Persisted SMS or email transport status and available safe failure information. Null for voice calls, two-way chats and missing artifacts., defaults to None
    :type delivery: CommunicationDelivery, optional
    :param analysis: Reference to this attempt's authoritative result in run analysis, including later corrections. Null when no owned result is available., defaults to None
    :type analysis: CommunicationAnalysisReference, optional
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
        description="Permitted evidence for this attempt. Calls and chats can return structured dialogue, and calls can return a recording on request. Messages and emails retain their rendered bodies. Null when no permitted evidence is available.",
    )
    provider: Optional[ConversationProvider] = Field(
        default=None,
        description="Selected lifecycle and analysis observations from this attempt's Call or Chat provider. Null for other channels or when no owned artifact is available.",
    )
    outcomes: Optional[ConversationOutcomes] = Field(
        default=None,
        description="Tremi's automation outcomes for this exact Call or Chat attempt. Null when no applicable artifact is available.",
    )
    delivery: Optional[CommunicationDelivery] = Field(
        default=None,
        description="Persisted SMS or email transport status and available safe failure information. Null for voice calls, two-way chats and missing artifacts.",
    )
    analysis: Optional[CommunicationAnalysisReference] = Field(
        default=None,
        description="Reference to this attempt's authoritative result in run analysis, including later corrections. Null when no owned result is available.",
    )
