from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .status572enum import Status572Enum


class PublicAutomationRunReceipt(BaseModel):
    """Return run identity, status, and the current outreach schedule.

    :param id: UUID of the accepted run. Retrieve it by this ID or find it in the run list., defaults to None
    :type id: str, optional
    :param metadata: Metadata supplied when starting this run, including on an exact retry. Run list and detail return the current metadata., defaults to None
    :type metadata: Dict[str, Any], optional
    :param automation_id: UUID of the automation that owns this resource or configuration., defaults to None
    :type automation_id: str, optional
    :param automation_version: Numbered, published automation configuration to execute or inspect., defaults to None
    :type automation_version: int, optional
    :param status: * `pending` - Pending * `active` - Active * `completed` - Completed * `unsatisfied` - Unsatisfied * `cancelling` - Cancelling * `cancelled` - Cancelled * `failed` - Failed * `expired` - Expired
    :type status: Status572Enum
    :param scheduled_at: Caller-requested start time, before adjustments for configured hours., defaults to None
    :type scheduled_at: str, optional
    :param effective_scheduled_at: First-outreach time after applying the automation's scheduling policies., defaults to None
    :type effective_scheduled_at: str, optional
    :param started_at: Time execution actually began, when work has started., defaults to None
    :type started_at: str, optional
    """

    id: Optional[str] = Field(
        default=None,
        description="UUID of the accepted run. Retrieve it by this ID or find it in the run list.",
    )
    metadata: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Metadata supplied when starting this run, including on an exact retry. Run list and detail return the current metadata.",
    )
    automation_id: Optional[str] = Field(
        default=None,
        description="UUID of the automation that owns this resource or configuration.",
    )
    automation_version: Optional[int] = Field(
        default=None,
        description="Numbered, published automation configuration to execute or inspect.",
    )
    status: Status572Enum = Field(
        description="* `pending` - Pending * `active` - Active * `completed` - Completed * `unsatisfied` - Unsatisfied * `cancelling` - Cancelling * `cancelled` - Cancelled * `failed` - Failed * `expired` - Expired"
    )
    scheduled_at: Optional[str] = Field(
        default=None,
        description="Caller-requested start time, before adjustments for configured hours.",
    )
    effective_scheduled_at: Optional[str] = Field(
        default=None,
        description="First-outreach time after applying the automation's scheduling policies.",
    )
    started_at: Optional[str] = Field(
        default=None,
        description="Time execution actually began, when work has started.",
    )
