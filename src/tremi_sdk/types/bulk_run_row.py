from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel


class BulkRunRow(BaseModel):
    """Mapped cells and stable source position, independent of table sorting.

    :param row_id: Caller-provided row identifier used to map the input row back to its run.
    :type row_id: str
    :param position: Zero-based position of this row in the original source order.
    :type position: int
    :param selected: Whether to include this row in validation and batch acceptance., defaults to None
    :type selected: bool, optional
    :param inputs: Map automation input names to raw cell values to normalize for this row.
    :type inputs: Dict[str, Any]
    :param metadata: Caller-chosen keys and JSON values to store on the run created for this selected row. Use these to associate the run with an external record., defaults to None
    :type metadata: Dict[str, Any], optional
    :param scheduled_at: Caller-requested start time, before adjustments for configured hours., defaults to None
    :type scheduled_at: str, optional
    """

    row_id: str = Field(
        description="Caller-provided row identifier used to map the input row back to its run."
    )
    position: int = Field(
        description="Zero-based position of this row in the original source order."
    )
    selected: Optional[bool] = Field(
        default=None,
        description="Whether to include this row in validation and batch acceptance.",
    )
    inputs: Dict[str, Any] = Field(
        description="Map automation input names to raw cell values to normalize for this row."
    )
    metadata: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Caller-chosen keys and JSON values to store on the run created for this selected row. Use these to associate the run with an external record.",
    )
    scheduled_at: Optional[str] = Field(
        default=None,
        description="Caller-requested start time, before adjustments for configured hours.",
    )
