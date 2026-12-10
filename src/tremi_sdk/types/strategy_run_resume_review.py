from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class StrategyRunResumeReview(BaseModel):
    """Bind review approval to one displayed checkpoint and analysis revision.

    :param acknowledgment_revision: Revision of the run's review acknowledgment. Send the value from the current analysis to protect against stale edits and actions.
    :type acknowledgment_revision: int
    :param analysis_revision: Revision of the visible analysis. Send the current revision with a correction to avoid overwriting later changes.
    :type analysis_revision: int
    :param review_action_id: ID of the action that is waiting for the caller's review.
    :type review_action_id: str
    """

    acknowledgment_revision: int = Field(
        description="Revision of the run's review acknowledgment. Send the value from the current analysis to protect against stale edits and actions."
    )
    analysis_revision: int = Field(
        description="Revision of the visible analysis. Send the current revision with a correction to avoid overwriting later changes."
    )
    review_action_id: str = Field(
        description="ID of the action that is waiting for the caller's review."
    )
