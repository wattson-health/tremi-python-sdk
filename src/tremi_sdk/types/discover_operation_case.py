from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .trigger_enum import TriggerEnum
from .page_context import PageContext
from .catalog_restriction import CatalogRestriction
from .discovery_intent import DiscoveryIntent
from .discovery_interactions import DiscoveryInteractions


class DiscoverOperationCase(BaseModel):
    """Discover from the full authorized catalog before restricting model evidence.

    :param trigger: * `automatic` - automatic * `explicit` - explicit
    :type trigger: TriggerEnum
    :param page_context: Ordered request-local observations with an optional explicitly active page., defaults to None
    :type page_context: PageContext, optional
    :param automation_context: An ordered restriction of the real workspace catalog., defaults to None
    :type automation_context: CatalogRestriction, optional
    :param user_intent: Optional goal for discovery beyond the selected page., defaults to None
    :type user_intent: DiscoveryIntent, optional
    :param interaction_context: Authorized facts and optional session familiarity for discovery., defaults to None
    :type interaction_context: DiscoveryInteractions, optional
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
    user_intent: Optional[DiscoveryIntent] = Field(
        default=None,
        description="Optional goal for discovery beyond the selected page.",
    )
    interaction_context: Optional[DiscoveryInteractions] = Field(
        default=None,
        description="Authorized facts and optional session familiarity for discovery.",
    )
