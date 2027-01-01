from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .trigger_enum import TriggerEnum
from .page_context import PageContext
from .editor_automation import EditorAutomation
from .findings_intent import FindingsIntent
from .findings_interactions import FindingsInteractions


class FindingsOperationCase(BaseModel):
    """Propose additional findings within a selected phone or chat step.

    :param trigger: * `automatic` - automatic * `explicit` - explicit
    :type trigger: TriggerEnum
    :param page_context: Ordered request-local observations with an optional explicitly active page., defaults to None
    :type page_context: PageContext, optional
    :param automation_context: Exact working draft, including changes that have not been saved., defaults to None
    :type automation_context: EditorAutomation, optional
    :param user_intent: Goal for additional extraction definitions.
    :type user_intent: FindingsIntent
    :param interaction_context: Retain prior decisions about finding definitions., defaults to None
    :type interaction_context: FindingsInteractions, optional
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
    user_intent: FindingsIntent = Field(
        description="Goal for additional extraction definitions."
    )
    interaction_context: Optional[FindingsInteractions] = Field(
        default=None, description="Retain prior decisions about finding definitions."
    )
