from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ConfiguredCapabilityInputProperty(BaseModel):
    """Describe one provider field without exposing its saved or default value.

    :param key: Exact provider property name used in input_mapping.
    :type key: str
    :param label: Human-readable field label supplied by the provider.
    :type label: str
    :param value_type: Provider value type. A suffix of [] denotes an array of the given item type.
    :type value_type: str
    :param required: Whether the provider requires a value from configuration, a default, or a mapping.
    :type required: bool
    :param has_saved_value: Whether the provider treats the saved property as populated.
    :type has_saved_value: bool
    :param has_default: Whether a provider default supplies a value when this property is absent from saved settings.
    :type has_default: bool
    :param runtime_override_supported: Whether discovery recommends using this property as a per-run mapping destination.
    :type runtime_override_supported: bool
    :param reload_on_change: Whether changing this saved selector can change the list of available properties.
    :type reload_on_change: bool
    """

    key: str = Field(description="Exact provider property name used in input_mapping.")
    label: str = Field(
        description="Human-readable field label supplied by the provider."
    )
    value_type: str = Field(
        description="Provider value type. A suffix of [] denotes an array of the given item type."
    )
    required: bool = Field(
        description="Whether the provider requires a value from configuration, a default, or a mapping."
    )
    has_saved_value: bool = Field(
        description="Whether the provider treats the saved property as populated."
    )
    has_default: bool = Field(
        description="Whether a provider default supplies a value when this property is absent from saved settings."
    )
    runtime_override_supported: bool = Field(
        description="Whether discovery recommends using this property as a per-run mapping destination."
    )
    reload_on_change: bool = Field(
        description="Whether changing this saved selector can change the list of available properties."
    )
