from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .communication_channel_enum import CommunicationChannelEnum
from .public_run_dispatch_status_enum import PublicRunDispatchStatusEnum
from .communication_attempt import CommunicationAttempt


class PublicRunDispatch(BaseModel):
    """A persisted dispatch or a scheduled step from the accepted run plan.

    :param dispatch_id: UUID of the saved outreach dispatch. Null for a scheduled step that has not materialized yet.
    :type dispatch_id: str
    :param order: One-based position of this step in the run’s outreach sequence.
    :type order: int
    :param channel: * `call` - Call * `chat` - Chat * `message` - Message * `email` - Email
    :type channel: CommunicationChannelEnum
    :param due_at: When this outreach step is scheduled to run, if a due time has been set.
    :type due_at: str
    :param status: * `scheduled` - Scheduled * `queued` - Queued * `in_progress` - In Progress * `paused` - Paused * `completed` - Completed * `failed` - Failed * `cancelled` - Cancelled * `skipped` - Skipped
    :type status: PublicRunDispatchStatusEnum
    :param attempts: Recorded communication attempts for this step in attempt-number order. An empty list means the step has no recorded attempts.
    :type attempts: List[CommunicationAttempt]
    """

    dispatch_id: Optional[str] = Field(
        description="UUID of the saved outreach dispatch. Null for a scheduled step that has not materialized yet."
    )
    order: int = Field(
        description="One-based position of this step in the run’s outreach sequence."
    )
    channel: CommunicationChannelEnum = Field(
        description="* `call` - Call * `chat` - Chat * `message` - Message * `email` - Email"
    )
    due_at: Optional[str] = Field(
        description="When this outreach step is scheduled to run, if a due time has been set."
    )
    status: PublicRunDispatchStatusEnum = Field(
        description="* `scheduled` - Scheduled * `queued` - Queued * `in_progress` - In Progress * `paused` - Paused * `completed` - Completed * `failed` - Failed * `cancelled` - Cancelled * `skipped` - Skipped"
    )
    attempts: List[CommunicationAttempt] = Field(
        description="Recorded communication attempts for this step in attempt-number order. An empty list means the step has no recorded attempts."
    )
