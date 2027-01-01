from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .trigger_enum import TriggerEnum
from .page_context import PageContext
from .match_automation import MatchAutomation
from .match_intent import MatchIntent
from .match_interactions import MatchInteractions


class MatchOperationCase(BaseModel):
    """Match selected inputs against one approved evidence scope.

    :param trigger: * `automatic` - automatic * `explicit` - explicit
    :type trigger: TriggerEnum
    :param page_context: Ordered request-local observations with an optional explicitly active page., defaults to None
    :type page_context: PageContext, optional
    :param automation_context: One pinned published form or explicitly supplied unsaved fields.
    :type automation_context: MatchAutomation
    :param user_intent: User guidance for resolving unclear source labels., defaults to None
    :type user_intent: MatchIntent, optional
    :param interaction_context: Facts and confirmed descriptors approved for source matching., defaults to None
    :type interaction_context: MatchInteractions, optional
    """

    trigger: TriggerEnum = Field(
        description="* `automatic` - automatic * `explicit` - explicit"
    )
    page_context: Optional[PageContext] = Field(
        default=None,
        description="Ordered request-local observations with an optional explicitly active page.",
    )
    automation_context: MatchAutomation = Field(
        description="One pinned published form or explicitly supplied unsaved fields."
    )
    user_intent: Optional[MatchIntent] = Field(
        default=None, description="User guidance for resolving unclear source labels."
    )
    interaction_context: Optional[MatchInteractions] = Field(
        default=None,
        description="Facts and confirmed descriptors approved for source matching.",
    )
