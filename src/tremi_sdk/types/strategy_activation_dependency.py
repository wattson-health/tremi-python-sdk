from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .kind0fb_enum import Kind0fbEnum


class StrategyActivationDependency(BaseModel):
    """A versioned action or event and its shared workflow usage.

    :param id: UUID of the configured capability checked during activation preflight.
    :type id: str
    :param name: Display name used to identify the selected resource to a person.
    :type name: str
    :param kind: * `action` - action * `event` - event
    :type kind: Kind0fbEnum
    :param version: Version number of the selected configuration, component, or recipe.
    :type version: int
    :param status: Current lifecycle of this configured capability. Resolve inactive dependencies before enabling the automation.
    :type status: str
    :param linked_strategy_count: Number of automations that depend on the configured capability.
    :type linked_strategy_count: int
    """

    id: str = Field(
        description="UUID of the configured capability checked during activation preflight."
    )
    name: str = Field(
        description="Display name used to identify the selected resource to a person."
    )
    kind: Kind0fbEnum = Field(description="* `action` - action * `event` - event")
    version: int = Field(
        description="Version number of the selected configuration, component, or recipe."
    )
    status: str = Field(
        description="Current lifecycle of this configured capability. Resolve inactive dependencies before enabling the automation."
    )
    linked_strategy_count: int = Field(
        description="Number of automations that depend on the configured capability."
    )
