from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class Citation(BaseModel):
    """One run and its inspected conversation attempts.

    :param run_id: Inspected run of the authorized automation.
    :type run_id: str
    :param attempt_ids: Inspected attempt IDs, empty for run-level evidence.
    :type attempt_ids: List[str]
    """

    run_id: str = Field(description="Inspected run of the authorized automation.")
    attempt_ids: List[str] = Field(
        description="Inspected attempt IDs, empty for run-level evidence."
    )
