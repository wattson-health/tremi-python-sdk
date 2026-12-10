from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel
from .public_configured_capability_kind_enum import PublicConfiguredCapabilityKindEnum
from .public_configured_capability_status_enum import (
    PublicConfiguredCapabilityStatusEnum,
)


class PatchedPublicConfiguredCapability(BaseModel):
    """Discover or configure a reusable component without exposing provider receipts.

    :param id: Stable UUID for this Strategy resource., defaults to None
    :type id: str, optional
    :param connection: Authorized provider account used by this capability., defaults to None
    :type connection: str, optional
    :param provider: Integration that owns the selected app, account or component., defaults to None
    :type provider: str, optional
    :param name: Organization-visible name used in Strategy capability selectors., defaults to None
    :type name: str, optional
    :param description: Optional explanation of the external event or action., defaults to None
    :type description: str, optional
    :param kind: * `event` - Event * `action` - Action, defaults to None
    :type kind: PublicConfiguredCapabilityKindEnum, optional
    :param status: * `draft` - Draft * `active` - Active * `disabled` - Disabled * `archived` - Archived, defaults to None
    :type status: PublicConfiguredCapabilityStatusEnum, optional
    :param version: Monotonic provider-configuration version managed by the model manager., defaults to None
    :type version: int, optional
    :param app_key: Provider-stable application identifier., defaults to None
    :type app_key: str, optional
    :param app_name: Provider application display name captured during authoring., defaults to None
    :type app_name: str, optional
    :param component_key: Provider-stable event or action component identifier., defaults to None
    :type component_key: str, optional
    :param component_name: Provider component display name captured during authoring., defaults to None
    :type component_name: str, optional
    :param component_version: Exact provider component version configured for deployment., defaults to None
    :type component_version: str, optional
    :param configured_properties: Values supplied for the selected component's configurable properties., defaults to None
    :type configured_properties: Dict[str, Any], optional
    :param configured_property_labels: Display labels saved for the selected option values., defaults to None
    :type configured_property_labels: Dict[str, str], optional
    :param configuration_state_id: Provider state token that links dependent option lookups to the configuration being edited., defaults to None
    :type configuration_state_id: str, optional
    :param activation_error_code: Stable non-secret code for the latest deployment failure., defaults to None
    :type activation_error_code: str, optional
    """

    id: Optional[str] = Field(
        default=None, description="Stable UUID for this Strategy resource."
    )
    connection: Optional[str] = Field(
        default=None, description="Authorized provider account used by this capability."
    )
    provider: Optional[str] = Field(
        default=None,
        description="Integration that owns the selected app, account or component.",
    )
    name: Optional[str] = Field(
        default=None,
        description="Organization-visible name used in Strategy capability selectors.",
    )
    description: Optional[str] = Field(
        default=None,
        description="Optional explanation of the external event or action.",
    )
    kind: Optional[PublicConfiguredCapabilityKindEnum] = Field(
        default=None, description="* `event` - Event * `action` - Action"
    )
    status: Optional[PublicConfiguredCapabilityStatusEnum] = Field(
        default=None,
        description="* `draft` - Draft * `active` - Active * `disabled` - Disabled * `archived` - Archived",
    )
    version: Optional[int] = Field(
        default=None,
        description="Monotonic provider-configuration version managed by the model manager.",
    )
    app_key: Optional[str] = Field(
        default=None, description="Provider-stable application identifier."
    )
    app_name: Optional[str] = Field(
        default=None,
        description="Provider application display name captured during authoring.",
    )
    component_key: Optional[str] = Field(
        default=None,
        description="Provider-stable event or action component identifier.",
    )
    component_name: Optional[str] = Field(
        default=None,
        description="Provider component display name captured during authoring.",
    )
    component_version: Optional[str] = Field(
        default=None,
        description="Exact provider component version configured for deployment.",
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
    activation_error_code: Optional[str] = Field(
        default=None,
        description="Stable non-secret code for the latest deployment failure.",
    )
