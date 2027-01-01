from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .public_run_recipient import PublicRunRecipient
from .status572enum import Status572Enum
from .pursuit_status_enum import PursuitStatusEnum
from .strategy_run_acknowledgment_state import StrategyRunAcknowledgmentState
from .public_run_review_controls import PublicRunReviewControls


class PublicAutomationRun(BaseModel):
    """Expose a stable run outcome and review controls.

    :param id: Stable UUID for this Strategy resource., defaults to None
    :type id: str, optional
    :param recipient: Bounded run identification from permitted communication destinations and selected values.
    :type recipient: PublicRunRecipient
    :param automation_id: UUID of the automation that owns this resource or configuration., defaults to None
    :type automation_id: str, optional
    :param automation_name: Current name of the automation in the run's organization. Null if the automation is unavailable., defaults to None
    :type automation_name: str, optional
    :param automation_version: Numbered, published automation configuration to execute or inspect., defaults to None
    :type automation_version: int, optional
    :param is_test: True for a real delivery test of a single saved communication., defaults to None
    :type is_test: bool, optional
    :param communication_run: Identifier of the linked run in hosted Tremi. Null when no communication run is linked., defaults to None
    :type communication_run: str, optional
    :param group_id: UUID of the containing batch, or null for a run outside a batch., defaults to None
    :type group_id: str, optional
    :param metadata: Current caller-supplied metadata on this run. Keys map to JSON values. Batch metadata is stored separately on the group., defaults to None
    :type metadata: Dict[str, Any], optional
    :param status: * `pending` - Pending * `active` - Active * `completed` - Completed * `unsatisfied` - Unsatisfied * `cancelling` - Cancelling * `cancelled` - Cancelled * `failed` - Failed * `expired` - Expired
    :type status: Status572Enum
    :param pursuit_status: * `pending` - Pending * `active` - Active * `stopping` - Stopping * `stopped` - Stopped * `exhausted` - Exhausted * `cancelled` - Cancelled * `failed` - Failed
    :type pursuit_status: PursuitStatusEnum
    :param scheduled_at: Requested first-outreach time, before applying allowed hours., defaults to None
    :type scheduled_at: str, optional
    :param effective_scheduled_at: First-outreach time after applying the frozen hours policy., defaults to None
    :type effective_scheduled_at: str, optional
    :param outcome: Safe final run outcome available to APIs and downstream actions., defaults to None
    :type outcome: Any, optional
    :param failure_code: Stable non-secret code for an unrecoverable run failure., defaults to None
    :type failure_code: str, optional
    :param created_at: Time Tremi first saved this record., defaults to None
    :type created_at: str, optional
    :param started_at: When the run entered active objective pursuit., defaults to None
    :type started_at: str, optional
    :param completed_at: When the overall run became completed., defaults to None
    :type completed_at: str, optional
    :param cancelled_at: When cancellation reached its terminal state., defaults to None
    :type cancelled_at: str, optional
    :param failed_at: When an unrecoverable run failure occurred., defaults to None
    :type failed_at: str, optional
    :param expired_at: When the objective remained unmet past its completion deadline., defaults to None
    :type expired_at: str, optional
    :param analysis_revision: Revision of captured analysis and user corrections., defaults to None
    :type analysis_revision: int, optional
    :param acknowledgment_revision: Monotonic release revision protecting against stale acknowledgments., defaults to None
    :type acknowledgment_revision: int, optional
    :param acknowledgment: Safe release eligibility and confirmation required for retrying failed effects.
    :type acknowledgment: StrategyRunAcknowledgmentState
    :param action_controls: Expose the waiting checkpoint and whether its review can continue.
    :type action_controls: PublicRunReviewControls
    """

    id: Optional[str] = Field(
        default=None, description="Stable UUID for this Strategy resource."
    )
    recipient: PublicRunRecipient = Field(
        description="Bounded run identification from permitted communication destinations and selected values."
    )
    automation_id: Optional[str] = Field(
        default=None,
        description="UUID of the automation that owns this resource or configuration.",
    )
    automation_name: Optional[str] = Field(
        default=None,
        description="Current name of the automation in the run's organization. Null if the automation is unavailable.",
    )
    automation_version: Optional[int] = Field(
        default=None,
        description="Numbered, published automation configuration to execute or inspect.",
    )
    is_test: Optional[bool] = Field(
        default=None,
        description="True for a real delivery test of a single saved communication.",
    )
    communication_run: Optional[str] = Field(
        default=None,
        description="Identifier of the linked run in hosted Tremi. Null when no communication run is linked.",
    )
    group_id: Optional[str] = Field(
        default=None,
        description="UUID of the containing batch, or null for a run outside a batch.",
    )
    metadata: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Current caller-supplied metadata on this run. Keys map to JSON values. Batch metadata is stored separately on the group.",
    )
    status: Status572Enum = Field(
        description="* `pending` - Pending * `active` - Active * `completed` - Completed * `unsatisfied` - Unsatisfied * `cancelling` - Cancelling * `cancelled` - Cancelled * `failed` - Failed * `expired` - Expired"
    )
    pursuit_status: PursuitStatusEnum = Field(
        description="* `pending` - Pending * `active` - Active * `stopping` - Stopping * `stopped` - Stopped * `exhausted` - Exhausted * `cancelled` - Cancelled * `failed` - Failed"
    )
    scheduled_at: Optional[str] = Field(
        default=None,
        description="Requested first-outreach time, before applying allowed hours.",
    )
    effective_scheduled_at: Optional[str] = Field(
        default=None,
        description="First-outreach time after applying the frozen hours policy.",
    )
    outcome: Optional[Any] = Field(
        default=None,
        description="Safe final run outcome available to APIs and downstream actions.",
    )
    failure_code: Optional[str] = Field(
        default=None,
        description="Stable non-secret code for an unrecoverable run failure.",
    )
    created_at: Optional[str] = Field(
        default=None, description="Time Tremi first saved this record."
    )
    started_at: Optional[str] = Field(
        default=None, description="When the run entered active objective pursuit."
    )
    completed_at: Optional[str] = Field(
        default=None, description="When the overall run became completed."
    )
    cancelled_at: Optional[str] = Field(
        default=None, description="When cancellation reached its terminal state."
    )
    failed_at: Optional[str] = Field(
        default=None, description="When an unrecoverable run failure occurred."
    )
    expired_at: Optional[str] = Field(
        default=None,
        description="When the objective remained unmet past its completion deadline.",
    )
    analysis_revision: Optional[int] = Field(
        default=None, description="Revision of captured analysis and user corrections."
    )
    acknowledgment_revision: Optional[int] = Field(
        default=None,
        description="Monotonic release revision protecting against stale acknowledgments.",
    )
    acknowledgment: StrategyRunAcknowledgmentState = Field(
        description="Safe release eligibility and confirmation required for retrying failed effects."
    )
    action_controls: PublicRunReviewControls = Field(
        description="Expose the waiting checkpoint and whether its review can continue."
    )
