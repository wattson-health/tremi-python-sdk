from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .public_bulk_run_result_row import PublicBulkRunResultRow


class PublicBulkRunResult(BaseModel):
    """Return the group and its frozen acceptance receipt for exact retries.

    :param batch_id: UUID of the stable acceptance receipt. Use group_id for current batch progress.
    :type batch_id: str
    :param rows: Accepted rows mapped from each caller-provided row_id to its run_id, with requested and effective schedules. Replays return the original mapping.
    :type rows: List[PublicBulkRunResultRow]
    :param group_id: UUID of the accepted run group, or null if the receipt has no linked group. Each accepted row still has its own run_id.
    :type group_id: str
    """

    batch_id: str = Field(
        description="UUID of the stable acceptance receipt. Use group_id for current batch progress."
    )
    rows: List[PublicBulkRunResultRow] = Field(
        description="Accepted rows mapped from each caller-provided row_id to its run_id, with requested and effective schedules. Replays return the original mapping."
    )
    group_id: Optional[str] = Field(
        description="UUID of the accepted run group, or null if the receipt has no linked group. Each accepted row still has its own run_id."
    )
