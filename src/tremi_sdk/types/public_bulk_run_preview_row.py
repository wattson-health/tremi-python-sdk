from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from typing import List
from .utils.base_model import BaseModel


class PublicBulkRunPreviewRow(BaseModel):
    """Report row errors and effective schedules without echoing resolved inputs.

    :param row_id: Caller-provided row identifier used to map the input row back to its run.
    :type row_id: str
    :param selected: Whether to include this row in validation and batch acceptance.
    :type selected: bool
    :param metadata: The row-level JSON metadata that will be attached to this run if you submit the batch., defaults to None
    :type metadata: Dict[str, Any], optional
    :param errors: Validation problems that prevent this item or request from being accepted.
    :type errors: Dict[str, List[str]]
    :param scheduled_at: Caller-requested start time, before adjustments for configured hours.
    :type scheduled_at: str
    :param effective_scheduled_at: First-outreach time after applying the automation's scheduling policies.
    :type effective_scheduled_at: str
    """

    row_id: str = Field(
        description="Caller-provided row identifier used to map the input row back to its run."
    )
    selected: bool = Field(
        description="Whether to include this row in validation and batch acceptance."
    )
    metadata: Optional[Dict[str, Any]] = Field(
        default=None,
        description="The row-level JSON metadata that will be attached to this run if you submit the batch.",
    )
    errors: Dict[str, List[str]] = Field(
        description="Validation problems that prevent this item or request from being accepted."
    )
    scheduled_at: Optional[str] = Field(
        description="Caller-requested start time, before adjustments for configured hours."
    )
    effective_scheduled_at: Optional[str] = Field(
        description="First-outreach time after applying the automation's scheduling policies."
    )
