from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .status572enum import Status572Enum


class PublicTestDispatchReceipt(BaseModel):
    """Accepted test work, with the original step order and current run status.

    :param id: Run ID for inspecting the test's progress and attempts., defaults to None
    :type id: str, optional
    :param automation_id: UUID of the automation that owns this resource or configuration., defaults to None
    :type automation_id: str, optional
    :param is_test: Always true for a test dispatch., defaults to None
    :type is_test: bool, optional
    :param status: * `pending` - Pending * `active` - Active * `completed` - Completed * `unsatisfied` - Unsatisfied * `cancelling` - Cancelling * `cancelled` - Cancelled * `failed` - Failed * `expired` - Expired
    :type status: Status572Enum
    :param pursuit_step_key: Stable key of the communication accepted for this test., defaults to None
    :type pursuit_step_key: str, optional
    :param order: One-based position of the item in the owning sequence., defaults to None
    :type order: int, optional
    :param channel: Transport used for the communication, such as voice, AI text, SMS or email., defaults to None
    :type channel: str, optional
    """

    id: Optional[str] = Field(
        default=None,
        description="Run ID for inspecting the test's progress and attempts.",
    )
    automation_id: Optional[str] = Field(
        default=None,
        description="UUID of the automation that owns this resource or configuration.",
    )
    is_test: Optional[bool] = Field(
        default=None, description="Always true for a test dispatch."
    )
    status: Status572Enum = Field(
        description="* `pending` - Pending * `active` - Active * `completed` - Completed * `unsatisfied` - Unsatisfied * `cancelling` - Cancelling * `cancelled` - Cancelled * `failed` - Failed * `expired` - Expired"
    )
    pursuit_step_key: Optional[str] = Field(
        default=None,
        description="Stable key of the communication accepted for this test.",
    )
    order: Optional[int] = Field(
        default=None,
        description="One-based position of the item in the owning sequence.",
    )
    channel: Optional[str] = Field(
        default=None,
        description="Transport used for the communication, such as voice, AI text, SMS or email.",
    )
