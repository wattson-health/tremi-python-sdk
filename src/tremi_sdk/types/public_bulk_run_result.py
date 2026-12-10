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

    :param batch_id: UUID of the batch acceptance receipt. Use group_id for current batch progress.
    :type batch_id: str
    :param rows: Ordered batch entries with each row's selection and scheduling information.
    :type rows: List[PublicBulkRunResultRow]
    :param group_id: UUID of the batch associated with these runs.
    :type group_id: str
    """

    batch_id: str = Field(
        description="UUID of the batch acceptance receipt. Use group_id for current batch progress."
    )
    rows: List[PublicBulkRunResultRow] = Field(
        description="Ordered batch entries with each row's selection and scheduling information."
    )
    group_id: Optional[str] = Field(
        description="UUID of the batch associated with these runs."
    )
