from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .attempt_restriction import AttemptRestriction
from .clarification import Clarification


class AnalysisInteractions(BaseModel):
    """Limit selected evidence before any reading or provider dispatch.

    :param run_ids: Distinct authorized runs. Empty explicitly selects no evidence., defaults to None
    :type run_ids: List[str], optional
    :param attempts: Attempt-only restrictions. Unsupported attempt-only retrieval is rejected without reading broader evidence., defaults to None
    :type attempts: List[AttemptRestriction], optional
    :param clarifications: Prior questions and answers in conversational order., defaults to None
    :type clarifications: List[Clarification], optional
    """

    run_ids: Optional[List[str]] = Field(
        default=None,
        description="Distinct authorized runs. Empty explicitly selects no evidence.",
    )
    attempts: Optional[List[AttemptRestriction]] = Field(
        default=None,
        description="Attempt-only restrictions. Unsupported attempt-only retrieval is rejected without reading broader evidence.",
    )
    clarifications: Optional[List[Clarification]] = Field(
        default=None, description="Prior questions and answers in conversational order."
    )
