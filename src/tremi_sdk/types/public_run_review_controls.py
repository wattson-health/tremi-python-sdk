from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class PublicRunReviewControls(BaseModel):
    """Expose the waiting checkpoint and whether its review can continue.

    :param has_in_flight: Whether an action is already running for the current review state.
    :type has_in_flight: bool
    :param review_action_id: ID of the action that is waiting for the caller's review.
    :type review_action_id: str
    :param can_resume_review: Whether the current run can restart after review.
    :type can_resume_review: bool
    """

    has_in_flight: bool = Field(
        description="Whether an action is already running for the current review state."
    )
    review_action_id: Optional[str] = Field(
        description="ID of the action that is waiting for the caller's review."
    )
    can_resume_review: bool = Field(
        description="Whether the current run can restart after review."
    )
