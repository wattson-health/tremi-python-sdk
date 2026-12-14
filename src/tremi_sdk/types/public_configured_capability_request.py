from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel
from .public_configured_capability_kind_enum import PublicConfiguredCapabilityKindEnum


class PublicConfiguredCapabilityRequest(BaseModel):
    """Describe authored provider configuration fields for a reusable capability.

    :param connection: Authorized provider account used by this capability.
    :type connection: str
    :param name: Organization-visible name used in Strategy capability selectors.
    :type name: str
    :param description: Optional explanation of the external event or action., defaults to None
    :type description: str, optional
    :param kind: * `event` - Event * `action` - Action
    :type kind: PublicConfiguredCapabilityKindEnum
    :param app_key: Provider-stable application identifier.
    :type app_key: str
    :param app_name: Provider application display name captured during authoring.
    :type app_name: str
    :param component_key: Provider-stable event or action component identifier.
    :type component_key: str
    :param component_name: Provider component display name captured during authoring.
    :type component_name: str
    :param component_version: Exact provider component version configured for deployment.
    :type component_version: str
    :param configured_properties: Values supplied for the selected component's configurable properties., defaults to None
    :type configured_properties: Dict[str, Any], optional
    :param configured_property_labels: Display labels saved for the selected option values., defaults to None
    :type configured_property_labels: Dict[str, str], optional
    :param configuration_state_id: Provider state token that links dependent option lookups to the configuration being edited., defaults to None
    :type configuration_state_id: str, optional
    """

    connection: str = Field(
        description="Authorized provider account used by this capability."
    )
    name: str = Field(
        description="Organization-visible name used in Strategy capability selectors."
    )
    description: Optional[str] = Field(
        default=None,
        description="Optional explanation of the external event or action.",
    )
    kind: PublicConfiguredCapabilityKindEnum = Field(
        description="* `event` - Event * `action` - Action"
    )
    app_key: str = Field(description="Provider-stable application identifier.")
    app_name: str = Field(
        description="Provider application display name captured during authoring."
    )
    component_key: str = Field(
        description="Provider-stable event or action component identifier."
    )
    component_name: str = Field(
        description="Provider component display name captured during authoring."
    )
    component_version: str = Field(
        description="Exact provider component version configured for deployment."
    )
    configured_properties: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Values supplied for the selected component's configurable properties.",
    )
    configured_property_labels: Optional[Dict[str, str]] = Field(
        default=None, description="Display labels saved for the selected option values."
    )
    configuration_state_id: Optional[str] = Field(
        default=None,
        description="Provider state token that links dependent option lookups to the configuration being edited.",
    )
