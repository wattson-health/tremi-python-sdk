from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .trigger_enum import TriggerEnum
from .population_page_context import PopulationPageContext
from .population_automation import PopulationAutomation
from .population_intent import PopulationIntent
from .population_interactions import PopulationInteractions


class PopulateOperationCase(BaseModel):
    """Remote population is read-only and does not transport browser values.

    :param trigger: * `automatic` - automatic * `explicit` - explicit
    :type trigger: TriggerEnum
    :param page_context: Ordered page descriptors, preserving the explicit active page., defaults to None
    :type page_context: PopulationPageContext, optional
    :param automation_context: Authorized published form or locally declared unsaved inputs.
    :type automation_context: PopulationAutomation
    :param user_intent: Distinguish a deliberate fill from a reviewed suggestion., defaults to None
    :type user_intent: PopulationIntent, optional
    :param interaction_context: One form scope or one collection scope with unique ordered references.
    :type interaction_context: PopulationInteractions
    """

    trigger: TriggerEnum = Field(
        description="* `automatic` - automatic * `explicit` - explicit"
    )
    page_context: Optional[PopulationPageContext] = Field(
        default=None,
        description="Ordered page descriptors, preserving the explicit active page.",
    )
    automation_context: PopulationAutomation = Field(
        description="Authorized published form or locally declared unsaved inputs."
    )
    user_intent: Optional[PopulationIntent] = Field(
        default=None,
        description="Distinguish a deliberate fill from a reviewed suggestion.",
    )
    interaction_context: PopulationInteractions = Field(
        description="One form scope or one collection scope with unique ordered references."
    )
