from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .clarification import Clarification
from .business_fact import BusinessFact


class CommunicationInteractions(BaseModel):
    """Select at most one existing step and preserve clarification order.

    :param step_key: Existing step in the working draft. Omit for a new communication., defaults to None
    :type step_key: str, optional
    :param clarifications: Prior questions and answers in conversational order., defaults to None
    :type clarifications: List[Clarification], optional
    :param facts: Caller-supplied facts in meaningful order, distinct from verified workspace resources., defaults to None
    :type facts: List[BusinessFact], optional
    """

    step_key: Optional[str] = Field(
        default=None,
        description="Existing step in the working draft. Omit for a new communication.",
    )
    clarifications: Optional[List[Clarification]] = Field(
        default=None, description="Prior questions and answers in conversational order."
    )
    facts: Optional[List[BusinessFact]] = Field(
        default=None,
        description="Caller-supplied facts in meaningful order, distinct from verified workspace resources.",
    )
