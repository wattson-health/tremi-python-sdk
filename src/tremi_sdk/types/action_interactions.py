from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .clarification import Clarification
from .business_fact import BusinessFact


class ActionInteractions(BaseModel):
    """Exact action selection and ordered clarifications.

    :param action_key: Existing completion action to refine. Omit to propose a new action., defaults to None
    :type action_key: str, optional
    :param clarifications: Prior questions and answers in conversational order., defaults to None
    :type clarifications: List[Clarification], optional
    :param facts: Caller-supplied facts in meaningful order, distinct from verified workspace resources., defaults to None
    :type facts: List[BusinessFact], optional
    """

    action_key: Optional[str] = Field(
        default=None,
        description="Existing completion action to refine. Omit to propose a new action.",
    )
    clarifications: Optional[List[Clarification]] = Field(
        default=None, description="Prior questions and answers in conversational order."
    )
    facts: Optional[List[BusinessFact]] = Field(
        default=None,
        description="Caller-supplied facts in meaningful order, distinct from verified workspace resources.",
    )
