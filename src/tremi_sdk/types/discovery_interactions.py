from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .observed_relationship import ObservedRelationship
from .business_fact import BusinessFact
from .clarification import Clarification


class DiscoveryInteractions(BaseModel):
    """Authorized facts and optional session familiarity for discovery.

    :param familiar_automation_ids: Distinct IDs familiar from this session on the active page, in the allowed catalog., defaults to None
    :type familiar_automation_ids: List[str], optional
    :param observed_relationships: Qualified live observations associated with known structural identities. Shared only with permission and never disclosed to the provider., defaults to None
    :type observed_relationships: List[ObservedRelationship], optional
    :param reuse_familiarity: Use approved familiarity and saved relationships. Defaults to true., defaults to None
    :type reuse_familiarity: bool, optional
    :param facts: Caller-supplied facts in meaningful order, distinct from verified workspace resources., defaults to None
    :type facts: List[BusinessFact], optional
    :param clarifications: Prior questions and answers in conversational order., defaults to None
    :type clarifications: List[Clarification], optional
    """

    familiar_automation_ids: Optional[List[str]] = Field(
        default=None,
        description="Distinct IDs familiar from this session on the active page, in the allowed catalog.",
    )
    observed_relationships: Optional[List[ObservedRelationship]] = Field(
        default=None,
        description="Qualified live observations associated with known structural identities. Shared only with permission and never disclosed to the provider.",
    )
    reuse_familiarity: Optional[bool] = Field(
        default=None,
        description="Use approved familiarity and saved relationships. Defaults to true.",
    )
    facts: Optional[List[BusinessFact]] = Field(
        default=None,
        description="Caller-supplied facts in meaningful order, distinct from verified workspace resources.",
    )
    clarifications: Optional[List[Clarification]] = Field(
        default=None, description="Prior questions and answers in conversational order."
    )
