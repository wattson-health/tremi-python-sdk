from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class PublicRunGroupRow(BaseModel):
    """Map the caller's row identifier to the accepted automation run ID.

    :param row_id: Caller-provided row identifier used to map the input row back to its run., defaults to None
    :type row_id: str, optional
    :param run_id: UUID of a specific execution of an automation., defaults to None
    :type run_id: str, optional
    """

    row_id: Optional[str] = Field(
        default=None,
        description="Caller-provided row identifier used to map the input row back to its run.",
    )
    run_id: Optional[str] = Field(
        default=None, description="UUID of a specific execution of an automation."
    )
