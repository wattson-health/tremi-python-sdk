from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .trigger_enum import TriggerEnum
from .page_context import PageContext
from .mapping_automation import MappingAutomation
from .mapping_intent import MappingIntent
from .mapping_interactions import MappingInteractions


class OutputMappingsOperationCase(BaseModel):
    """Suggest compatible editable targets for the exact selected findings.

    :param trigger: * `automatic` - automatic * `explicit` - explicit
    :type trigger: TriggerEnum
    :param page_context: Ordered request-local observations with an optional explicitly active page., defaults to None
    :type page_context: PageContext, optional
    :param automation_context: Use published, authorized saved relationships for the selected automation., defaults to None
    :type automation_context: MappingAutomation, optional
    :param user_intent: Optional mapping guidance without result values., defaults to None
    :type user_intent: MappingIntent, optional
    :param interaction_context: Selected scalar descriptors and explicitly shared hints.
    :type interaction_context: MappingInteractions
    """

    trigger: TriggerEnum = Field(
        description="* `automatic` - automatic * `explicit` - explicit"
    )
    page_context: Optional[PageContext] = Field(
        default=None,
        description="Ordered request-local observations with an optional explicitly active page.",
    )
    automation_context: Optional[MappingAutomation] = Field(
        default=None,
        description="Use published, authorized saved relationships for the selected automation.",
    )
    user_intent: Optional[MappingIntent] = Field(
        default=None, description="Optional mapping guidance without result values."
    )
    interaction_context: MappingInteractions = Field(
        description="Selected scalar descriptors and explicitly shared hints."
    )
