from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class PublicBulkRunResultRow(BaseModel):
    """Associate the caller's row identifier with one accepted run.

    :param row_id: Caller-provided row identifier used to map the input row back to its run.
    :type row_id: str
    :param run_id: UUID of a specific execution of an automation.
    :type run_id: str
    :param scheduled_at: Caller-requested start time, before adjustments for configured hours.
    :type scheduled_at: str
    :param effective_scheduled_at: First-outreach time after applying the automation's scheduling policies.
    :type effective_scheduled_at: str
    """

    row_id: str = Field(
        description="Caller-provided row identifier used to map the input row back to its run."
    )
    run_id: str = Field(description="UUID of a specific execution of an automation.")
    scheduled_at: Optional[str] = Field(
        description="Caller-requested start time, before adjustments for configured hours."
    )
    effective_scheduled_at: Optional[str] = Field(
        description="First-outreach time after applying the automation's scheduling policies."
    )
