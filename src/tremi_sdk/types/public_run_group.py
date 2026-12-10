from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .accepted_strategy_version_state_enum import AcceptedStrategyVersionStateEnum
from .communication_run_status_enum import CommunicationRunStatusEnum


class PublicRunGroup(BaseModel):
    """Summarize a group and available operations without exposing member identity data.

    :param id: UUID of the batch whose members and progress this response describes., defaults to None
    :type id: str, optional
    :param name: Display name used to identify the selected resource to a person., defaults to None
    :type name: str, optional
    :param metadata: String keys and values attached to the whole batch at submission. Individual runs in the batch can carry their own separate metadata., defaults to None
    :type metadata: Dict[str, str], optional
    :param automation_id: UUID of the automation that owns this resource or configuration., defaults to None
    :type automation_id: str, optional
    :param automation_name: Display name of the automation at the time represented by this response., defaults to None
    :type automation_name: str, optional
    :param accepted_automation_version: Published automation version shared by all known members of this batch. Null when the runs used different versions or version evidence is missing., defaults to None
    :type accepted_automation_version: int, optional
    :param accepted_strategy_version_state: * `known` - known * `mixed` - mixed * `unknown` - unknown
    :type accepted_strategy_version_state: AcceptedStrategyVersionStateEnum
    :param status: * `pending` - Pending * `in_progress` - In progress * `paused` - Paused * `cancelling` - Cancelling * `cancelled` - Cancelled * `completed` - Completed
    :type status: CommunicationRunStatusEnum
    :param created_at: Time Tremi first saved this record., defaults to None
    :type created_at: str, optional
    :param updated_at: Time this saved record most recently changed., defaults to None
    :type updated_at: str, optional
    :param cancellation_requested_at: When cancellation was requested for the group's remaining runs., defaults to None
    :type cancellation_requested_at: str, optional
    :param workflow_count: Number of accepted runs associated with this group., defaults to None
    :type workflow_count: int, optional
    :param attention_count: Number of group members that currently need review or operational attention., defaults to None
    :type attention_count: int, optional
    :param pending_count: Number of group members that have not started outreach., defaults to None
    :type pending_count: int, optional
    :param in_progress_count: Number of group members with outreach in progress., defaults to None
    :type in_progress_count: int, optional
    :param paused_count: Number of group members with outreach paused., defaults to None
    :type paused_count: int, optional
    :param cancelling_count: Number of group members still processing a cancellation request., defaults to None
    :type cancelling_count: int, optional
    :param cancelled_count: Number of group members that reached the cancelled state., defaults to None
    :type cancelled_count: int, optional
    :param completed_count: Number of group members whose outreach has finished., defaults to None
    :type completed_count: int, optional
    :param can_pause: Whether any eligible work remains to pause., defaults to None
    :type can_pause: bool, optional
    :param can_resume: Whether there is paused work that the caller can resume., defaults to None
    :type can_resume: bool, optional
    :param can_cancel: Whether any pending work can currently be cancelled., defaults to None
    :type can_cancel: bool, optional
    """

    id: Optional[str] = Field(
        default=None,
        description="UUID of the batch whose members and progress this response describes.",
    )
    name: Optional[str] = Field(
        default=None,
        description="Display name used to identify the selected resource to a person.",
    )
    metadata: Optional[Dict[str, str]] = Field(
        default=None,
        description="String keys and values attached to the whole batch at submission. Individual runs in the batch can carry their own separate metadata.",
    )
    automation_id: Optional[str] = Field(
        default=None,
        description="UUID of the automation that owns this resource or configuration.",
    )
    automation_name: Optional[str] = Field(
        default=None,
        description="Display name of the automation at the time represented by this response.",
    )
    accepted_automation_version: Optional[int] = Field(
        default=None,
        description="Published automation version shared by all known members of this batch. Null when the runs used different versions or version evidence is missing.",
    )
    accepted_strategy_version_state: AcceptedStrategyVersionStateEnum = Field(
        description="* `known` - known * `mixed` - mixed * `unknown` - unknown"
    )
    status: CommunicationRunStatusEnum = Field(
        description="* `pending` - Pending * `in_progress` - In progress * `paused` - Paused * `cancelling` - Cancelling * `cancelled` - Cancelled * `completed` - Completed"
    )
    created_at: Optional[str] = Field(
        default=None, description="Time Tremi first saved this record."
    )
    updated_at: Optional[str] = Field(
        default=None, description="Time this saved record most recently changed."
    )
    cancellation_requested_at: Optional[str] = Field(
        default=None,
        description="When cancellation was requested for the group's remaining runs.",
    )
    workflow_count: Optional[int] = Field(
        default=None, description="Number of accepted runs associated with this group."
    )
    attention_count: Optional[int] = Field(
        default=None,
        description="Number of group members that currently need review or operational attention.",
    )
    pending_count: Optional[int] = Field(
        default=None,
        description="Number of group members that have not started outreach.",
    )
    in_progress_count: Optional[int] = Field(
        default=None, description="Number of group members with outreach in progress."
    )
    paused_count: Optional[int] = Field(
        default=None, description="Number of group members with outreach paused."
    )
    cancelling_count: Optional[int] = Field(
        default=None,
        description="Number of group members still processing a cancellation request.",
    )
    cancelled_count: Optional[int] = Field(
        default=None,
        description="Number of group members that reached the cancelled state.",
    )
    completed_count: Optional[int] = Field(
        default=None, description="Number of group members whose outreach has finished."
    )
    can_pause: Optional[bool] = Field(
        default=None, description="Whether any eligible work remains to pause."
    )
    can_resume: Optional[bool] = Field(
        default=None,
        description="Whether there is paused work that the caller can resume.",
    )
    can_cancel: Optional[bool] = Field(
        default=None, description="Whether any pending work can currently be cancelled."
    )
