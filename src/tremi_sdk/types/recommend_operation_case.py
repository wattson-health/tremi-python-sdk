from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .trigger_enum import TriggerEnum
from .page_context import PageContext
from .catalog_restriction import CatalogRestriction
from .recommendation_interactions import RecommendationInteractions


class RecommendOperationCase(BaseModel):
    """Rank enabled published automations using page structure and confirmed relationships.

    :param trigger: * `automatic` - automatic * `explicit` - explicit
    :type trigger: TriggerEnum
    :param page_context: Ordered request-local observations with an optional explicitly active page., defaults to None
    :type page_context: PageContext, optional
    :param automation_context: An ordered restriction of the real workspace catalog., defaults to None
    :type automation_context: CatalogRestriction, optional
    :param interaction_context: Request-local user history approved for use in ranking., defaults to None
    :type interaction_context: RecommendationInteractions, optional
    """

    trigger: TriggerEnum = Field(
        description="* `automatic` - automatic * `explicit` - explicit"
    )
    page_context: Optional[PageContext] = Field(
        default=None,
        description="Ordered request-local observations with an optional explicitly active page.",
    )
    automation_context: Optional[CatalogRestriction] = Field(
        default=None,
        description="An ordered restriction of the real workspace catalog.",
    )
    interaction_context: Optional[RecommendationInteractions] = Field(
        default=None,
        description="Request-local user history approved for use in ranking.",
    )
