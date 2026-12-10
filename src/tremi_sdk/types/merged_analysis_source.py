from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class MergedAnalysisSource(BaseModel):
    """Conversation identity used for navigation without duplicating its values.

    :param result_id: UUID of the observed or calculated result used as evidence.
    :type result_id: str
    :param communication_record_id: UUID of this individual communication attempt. Use it to read the transcript or message content for that attempt.
    :type communication_record_id: str
    :param communication_record_url: Relative URL for reading the exact communication attempt identified by communication_record_id, including an earlier retry., defaults to None
    :type communication_record_url: str, optional
    :param step_key: Stable key for the outreach step that owns this attempt or rule.
    :type step_key: str
    :param attempt_number: One-based number of this communication attempt within its dispatch.
    :type attempt_number: int
    :param channel: Transport used for the communication, such as voice, AI text, SMS or email.
    :type channel: str
    """

    result_id: str = Field(
        description="UUID of the observed or calculated result used as evidence."
    )
    communication_record_id: str = Field(
        description="UUID of this individual communication attempt. Use it to read the transcript or message content for that attempt."
    )
    communication_record_url: Optional[str] = Field(
        default=None,
        description="Relative URL for reading the exact communication attempt identified by communication_record_id, including an earlier retry.",
    )
    step_key: str = Field(
        description="Stable key for the outreach step that owns this attempt or rule."
    )
    attempt_number: int = Field(
        description="One-based number of this communication attempt within its dispatch."
    )
    channel: str = Field(
        description="Transport used for the communication, such as voice, AI text, SMS or email."
    )
