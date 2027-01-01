from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .trigger_enum import TriggerEnum
from .page_context import PageContext
from .editor_automation import EditorAutomation
from .communication_intent import CommunicationIntent
from .communication_interactions import CommunicationInteractions


class CommunicationDesignOperationCase(BaseModel):
    """Review one new or revised communication.

    :param trigger: * `automatic` - automatic * `explicit` - explicit
    :type trigger: TriggerEnum
    :param page_context: Ordered request-local observations with an optional explicitly active page., defaults to None
    :type page_context: PageContext, optional
    :param automation_context: Exact working draft, including changes that have not been saved., defaults to None
    :type automation_context: EditorAutomation, optional
    :param user_intent: Describe the exact scope of a channel-specific edit.
    :type user_intent: CommunicationIntent
    :param interaction_context: Select at most one existing step and preserve clarification order., defaults to None
    :type interaction_context: CommunicationInteractions, optional
    """

    trigger: TriggerEnum = Field(
        description="* `automatic` - automatic * `explicit` - explicit"
    )
    page_context: Optional[PageContext] = Field(
        default=None,
        description="Ordered request-local observations with an optional explicitly active page.",
    )
    automation_context: Optional[EditorAutomation] = Field(
        default=None,
        description="Exact working draft, including changes that have not been saved.",
    )
    user_intent: CommunicationIntent = Field(
        description="Describe the exact scope of a channel-specific edit."
    )
    interaction_context: Optional[CommunicationInteractions] = Field(
        default=None,
        description="Select at most one existing step and preserve clarification order.",
    )
