from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .observed_relationship import ObservedRelationship


class RecommendationInteractions(BaseModel):
    """Request-local user history approved for use in ranking.

    :param familiar_automation_ids: Distinct IDs familiar from this session on the active page, in the allowed catalog., defaults to None
    :type familiar_automation_ids: List[str], optional
    :param observed_relationships: Qualified live observations associated with known structural identities. Shared only with permission and never disclosed to the provider., defaults to None
    :type observed_relationships: List[ObservedRelationship], optional
    :param reuse_familiarity: Use approved familiarity and saved relationships. Defaults to true., defaults to None
    :type reuse_familiarity: bool, optional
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
