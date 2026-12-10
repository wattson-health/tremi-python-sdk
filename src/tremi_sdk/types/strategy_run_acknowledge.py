from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class StrategyRunAcknowledge(BaseModel):
    """Require the observed revision and explicit confirmation for ambiguous retries.

    :param acknowledgment_revision: Revision of the run's review acknowledgment. Send the value from the current analysis to protect against stale edits and actions.
    :type acknowledgment_revision: int
    :param analysis_revision: Revision of the visible analysis. Send the current revision with a correction to avoid overwriting later changes., defaults to None
    :type analysis_revision: int, optional
    :param confirm_possible_duplicate: Explicitly confirm that repeating the action may duplicate an external effect., defaults to None
    :type confirm_possible_duplicate: bool, optional
    """

    acknowledgment_revision: int = Field(
        description="Revision of the run's review acknowledgment. Send the value from the current analysis to protect against stale edits and actions."
    )
    analysis_revision: Optional[int] = Field(
        default=None,
        description="Revision of the visible analysis. Send the current revision with a correction to avoid overwriting later changes.",
    )
    confirm_possible_duplicate: Optional[bool] = Field(
        default=None,
        description="Explicitly confirm that repeating the action may duplicate an external effect.",
    )
