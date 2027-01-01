from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .clarification import Clarification
from .business_fact import BusinessFact
from .field_definition import FieldDefinition


class FindingsInteractions(BaseModel):
    """Retain prior decisions about finding definitions.

    :param step_key: Existing step in the working draft. Omit for a new communication., defaults to None
    :type step_key: str, optional
    :param clarifications: Prior questions and answers in conversational order., defaults to None
    :type clarifications: List[Clarification], optional
    :param facts: Caller-supplied facts in meaningful order, distinct from verified workspace resources., defaults to None
    :type facts: List[BusinessFact], optional
    :param existing: Already reviewed findings, which must remain intact., defaults to None
    :type existing: List[FieldDefinition], optional
    :param excluded_findings: Finding keys or labels the user declined., defaults to None
    :type excluded_findings: List[str], optional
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
    existing: Optional[List[FieldDefinition]] = Field(
        default=None, description="Already reviewed findings, which must remain intact."
    )
    excluded_findings: Optional[List[str]] = Field(
        default=None, description="Finding keys or labels the user declined."
    )
