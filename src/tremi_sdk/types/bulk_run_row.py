from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel


class BulkRunRow(BaseModel):
    """Mapped cells and stable source position, independent of table sorting.

    :param row_id: Caller-provided identifier unique within the batch. Map this value to the run ID in the receipt.
    :type row_id: str
    :param position: Unique source position within this batch. Tremi sorts rows by this value before planning the schedule. Positions need not be consecutive.
    :type position: int
    :param selected: Whether to include this row in validation and batch acceptance., defaults to None
    :type selected: bool, optional
    :param inputs: Map automation input names to raw cell values to normalize for this row.
    :type inputs: Dict[str, Any]
    :param metadata: Caller-chosen keys and JSON values to store on the run created for this selected row. Use these to associate the run with an external record., defaults to None
    :type metadata: Dict[str, Any], optional
    :param scheduled_at: Optional requested start time. Null, blank and omission leave the row without an explicit time. Use an explicit UTC offset on a local time skipped or repeated during a daylight saving transition., defaults to None
    :type scheduled_at: str, optional
    """

    row_id: str = Field(
        description="Caller-provided identifier unique within the batch. Map this value to the run ID in the receipt."
    )
    position: int = Field(
        description="Unique source position within this batch. Tremi sorts rows by this value before planning the schedule. Positions need not be consecutive."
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
        description="Optional requested start time. Null, blank and omission leave the row without an explicit time. Use an explicit UTC offset on a local time skipped or repeated during a daylight saving transition.",
    )
