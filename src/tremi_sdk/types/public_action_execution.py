from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .public_action_execution_status_enum import PublicActionExecutionStatusEnum
from .public_action_skip_controls import PublicActionSkipControls


class PublicActionExecution(BaseModel):
    """Expose the canonical masked result and controls for an action execution.

    :param id: Stable UUID for this Strategy resource., defaults to None
    :type id: str, optional
    :param strategy_run: Completed Strategy run for completion actions; null for manual runs., defaults to None
    :type strategy_run: str, optional
    :param rerun_of: Original execution replayed by this independent manual action., defaults to None
    :type rerun_of: str, optional
    :param step_key: Stable completion-action identity within the run; empty for manual executions., defaults to None
    :type step_key: str, optional
    :param step_index: Zero-based execution order within the frozen completion chain., defaults to None
    :type step_index: int, optional
    :param status: * `pending` - Pending * `awaiting_review` - Awaiting review * `processing` - Processing * `retry_scheduled` - Retry scheduled * `blocked` - Blocked * `credit_held` - Credit limit reached * `succeeded` - Succeeded * `skipped` - Skipped * `exhausted` - Exhausted * `cancelled` - Cancelled
    :type status: PublicActionExecutionStatusEnum
    :param suspension_paused_at: When organization suspension paused this manual request. The organization may explicitly resume it after reinstatement., defaults to None
    :type suspension_paused_at: str, optional
    :param attempt_count: Number of provider execution attempts already made., defaults to None
    :type attempt_count: int, optional
    :param next_attempt_at: Earliest time a pending retry may execute., defaults to None
    :type next_attempt_at: str, optional
    :param completed_at: When the action reached any terminal state., defaults to None
    :type completed_at: str, optional
    :param result_payload: Stored result data returned by the completed action., defaults to None
    :type result_payload: Any, optional
    :param error_code: Stable non-secret code for the latest execution error., defaults to None
    :type error_code: str, optional
    :param skip_controls: Show whether the action can be skipped and which version to review.
    :type skip_controls: PublicActionSkipControls
    :param rerun_uses_analysis: Expose actual replay dependencies for accurate operator guidance., defaults to None
    :type rerun_uses_analysis: bool, optional
    :param workflow_actions_cancelled: Apply the original workflow's stop to its independent rerun surfaces., defaults to None
    :type workflow_actions_cancelled: bool, optional
    """

    id: Optional[str] = Field(
        default=None, description="Stable UUID for this Strategy resource."
    )
    strategy_run: Optional[str] = Field(
        default=None,
        description="Completed Strategy run for completion actions; null for manual runs.",
    )
    rerun_of: Optional[str] = Field(
        default=None,
        description="Original execution replayed by this independent manual action.",
    )
    step_key: Optional[str] = Field(
        default=None,
        description="Stable completion-action identity within the run; empty for manual executions.",
    )
    step_index: Optional[int] = Field(
        default=None,
        description="Zero-based execution order within the frozen completion chain.",
    )
    status: PublicActionExecutionStatusEnum = Field(
        description="* `pending` - Pending * `awaiting_review` - Awaiting review * `processing` - Processing * `retry_scheduled` - Retry scheduled * `blocked` - Blocked * `credit_held` - Credit limit reached * `succeeded` - Succeeded * `skipped` - Skipped * `exhausted` - Exhausted * `cancelled` - Cancelled"
    )
    suspension_paused_at: Optional[str] = Field(
        default=None,
        description="When organization suspension paused this manual request. The organization may explicitly resume it after reinstatement.",
    )
    attempt_count: Optional[int] = Field(
        default=None, description="Number of provider execution attempts already made."
    )
    next_attempt_at: Optional[str] = Field(
        default=None, description="Earliest time a pending retry may execute."
    )
    completed_at: Optional[str] = Field(
        default=None, description="When the action reached any terminal state."
    )
    result_payload: Optional[Any] = Field(
        default=None, description="Stored result data returned by the completed action."
    )
    error_code: Optional[str] = Field(
        default=None,
        description="Stable non-secret code for the latest execution error.",
    )
    skip_controls: PublicActionSkipControls = Field(
        description="Show whether the action can be skipped and which version to review."
    )
    rerun_uses_analysis: Optional[bool] = Field(
        default=None,
        description="Expose actual replay dependencies for accurate operator guidance.",
    )
    workflow_actions_cancelled: Optional[bool] = Field(
        default=None,
        description="Apply the original workflow's stop to its independent rerun surfaces.",
    )
