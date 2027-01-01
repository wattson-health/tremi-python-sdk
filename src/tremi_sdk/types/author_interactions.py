from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .selected_field import SelectedField
from .field_hint import FieldHint
from .clarification import Clarification
from .business_fact import BusinessFact


class AuthorInteractions(BaseModel):
    """Authorized selections and previous user decisions in review order.

    :param selected_fields: Ordered input sources and finding destinations across the supplied pages. At most twenty selections in total., defaults to None
    :type selected_fields: List[SelectedField], optional
    :param hints: Confirmed field keys and labels only, when explicitly shared., defaults to None
    :type hints: List[FieldHint], optional
    :param clarifications: Prior questions and answers in conversational order., defaults to None
    :type clarifications: List[Clarification], optional
    :param facts: Caller-supplied facts in meaningful order, distinct from verified workspace resources., defaults to None
    :type facts: List[BusinessFact], optional
    """

    selected_fields: Optional[List[SelectedField]] = Field(
        default=None,
        description="Ordered input sources and finding destinations across the supplied pages. At most twenty selections in total.",
    )
    hints: Optional[List[FieldHint]] = Field(
        default=None,
        description="Confirmed field keys and labels only, when explicitly shared.",
    )
    clarifications: Optional[List[Clarification]] = Field(
        default=None, description="Prior questions and answers in conversational order."
    )
    facts: Optional[List[BusinessFact]] = Field(
        default=None,
        description="Caller-supplied facts in meaningful order, distinct from verified workspace resources.",
    )
