from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .business_fact import BusinessFact
from .clarification import Clarification
from .field_hint import FieldHint
from .offered_match_source import OfferedMatchSource


class MatchInteractions(BaseModel):
    """Facts and confirmed descriptors approved for source matching.

    :param facts: Caller-supplied facts in meaningful order, distinct from verified workspace resources., defaults to None
    :type facts: List[BusinessFact], optional
    :param clarifications: Prior questions and answers in conversational order., defaults to None
    :type clarifications: List[Clarification], optional
    :param hints: Opt-in confirmed key and label pairs. Omit to withhold learned hints., defaults to None
    :type hints: List[FieldHint], optional
    :param source_descriptors: Exact authorized offer without private values. Empty excludes every source., defaults to None
    :type source_descriptors: List[OfferedMatchSource], optional
    """

    facts: Optional[List[BusinessFact]] = Field(
        default=None,
        description="Caller-supplied facts in meaningful order, distinct from verified workspace resources.",
    )
    clarifications: Optional[List[Clarification]] = Field(
        default=None, description="Prior questions and answers in conversational order."
    )
    hints: Optional[List[FieldHint]] = Field(
        default=None,
        description="Opt-in confirmed key and label pairs. Omit to withhold learned hints.",
    )
    source_descriptors: Optional[List[OfferedMatchSource]] = Field(
        default=None,
        description="Exact authorized offer without private values. Empty excludes every source.",
    )
