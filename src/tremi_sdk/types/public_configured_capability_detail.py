from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel
from .public_configured_capability_kind_enum import PublicConfiguredCapabilityKindEnum
from .status815enum import Status815Enum
from .configured_capability_input_property import ConfiguredCapabilityInputProperty


class PublicConfiguredCapabilityDetail(BaseModel):
    """Describe detail reads that optionally include an input contract.

    :param id: Stable UUID for this Strategy resource., defaults to None
    :type id: str, optional
    :param connection: Authorized provider account used by this capability.
    :type connection: str
    :param provider: Integration that owns the selected app, account or component., defaults to None
    :type provider: str, optional
    :param name: Organization-visible name used in Strategy capability selectors.
    :type name: str
    :param description: Optional explanation of the external event or action., defaults to None
    :type description: str, optional
    :param kind: * `event` - Event * `action` - Action
    :type kind: PublicConfiguredCapabilityKindEnum
    :param status: * `draft` - Draft * `active` - Active * `disabled` - Disabled * `archived` - Archived
    :type status: Status815Enum
    :param version: Monotonic provider-configuration version managed by the model manager., defaults to None
    :type version: int, optional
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
    :param activation_error_code: Stable non-secret code for the latest deployment failure., defaults to None
    :type activation_error_code: str, optional
    :param input_contract: Visible provider input fields for the saved settings. Present when requested., defaults to None
    :type input_contract: List[ConfiguredCapabilityInputProperty], optional
    """

    id: Optional[str] = Field(
        default=None, description="Stable UUID for this Strategy resource."
    )
    connection: str = Field(
        description="Authorized provider account used by this capability."
    )
    provider: Optional[str] = Field(
        default=None,
        description="Integration that owns the selected app, account or component.",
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
    status: Status815Enum = Field(
        description="* `draft` - Draft * `active` - Active * `disabled` - Disabled * `archived` - Archived"
    )
    version: Optional[int] = Field(
        default=None,
        description="Monotonic provider-configuration version managed by the model manager.",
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
    activation_error_code: Optional[str] = Field(
        default=None,
        description="Stable non-secret code for the latest deployment failure.",
    )
    input_contract: Optional[List[ConfiguredCapabilityInputProperty]] = Field(
        default=None,
        description="Visible provider input fields for the saved settings. Present when requested.",
    )
