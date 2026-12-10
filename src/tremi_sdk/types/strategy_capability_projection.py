from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .kind0fb_enum import Kind0fbEnum
from .required_dispatch_channels_any_of_enum import RequiredDispatchChannelsAnyOfEnum


class StrategyCapabilityProjection(BaseModel):
    """StrategyCapabilityProjection

    :param key: Stable machine-readable key referenced by related configuration or lookups.
    :type key: str
    :param name: Display name used to identify the selected resource to a person.
    :type name: str
    :param version: Version number of the selected configuration, component, or recipe.
    :type version: str
    :param kind: * `action` - action * `event` - event
    :type kind: Kind0fbEnum
    :param app_key: Stable app identifier returned by the provider's app catalog.
    :type app_key: str
    :param app_name: Name of the app that supplies this action or trigger.
    :type app_name: str
    :param description: Human-readable explanation displayed with this resource in the catalog or dashboard., defaults to None
    :type description: str, optional
    :param required_dispatch_channels_any_of: Communication channels of which at least one must be available for compatibility., defaults to None
    :type required_dispatch_channels_any_of: List[RequiredDispatchChannelsAnyOfEnum], optional
    """

    key: str = Field(
        description="Stable machine-readable key referenced by related configuration or lookups."
    )
    name: str = Field(
        description="Display name used to identify the selected resource to a person."
    )
    version: str = Field(
        description="Version number of the selected configuration, component, or recipe."
    )
    kind: Kind0fbEnum = Field(description="* `action` - action * `event` - event")
    app_key: str = Field(
        description="Stable app identifier returned by the provider's app catalog."
    )
    app_name: str = Field(
        description="Name of the app that supplies this action or trigger."
    )
    description: Optional[str] = Field(
        default=None,
        description="Human-readable explanation displayed with this resource in the catalog or dashboard.",
    )
    required_dispatch_channels_any_of: Optional[
        List[RequiredDispatchChannelsAnyOfEnum]
    ] = Field(
        default=None,
        description="Communication channels of which at least one must be available for compatibility.",
    )
