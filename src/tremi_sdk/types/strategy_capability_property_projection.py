from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .secret_enum import SecretEnum


class StrategyCapabilityPropertyProjection(BaseModel):
    """StrategyCapabilityPropertyProjection

    :param default: Value used when the caller or configured user leaves this field unset.
    :type default: Any
    :param key: Stable machine-readable key referenced by related configuration or lookups.
    :type key: str
    :param label: Human-readable name shown beside this resource or choice.
    :type label: str
    :param value_type: Type expected when evaluating or storing this value.
    :type value_type: str
    :param description: Human-readable explanation displayed with this resource in the catalog or dashboard., defaults to None
    :type description: str, optional
    :param required: Whether the user must supply this input or property to finish setup or execution., defaults to None
    :type required: bool, optional
    :param secret: * `False` - False, defaults to None
    :type secret: SecretEnum, optional
    :param options_supported: Whether the provider supports looking up choices for this property., defaults to None
    :type options_supported: bool, optional
    :param reload_on_change: Whether changing this property requires reloading its dependent configuration or options., defaults to None
    :type reload_on_change: bool, optional
    :param runtime_override_supported: Whether this capability property can be supplied by a run-time value source., defaults to None
    :type runtime_override_supported: bool, optional
    """

    default: Optional[Any] = Field(
        description="Value used when the caller or configured user leaves this field unset."
    )
    key: str = Field(
        description="Stable machine-readable key referenced by related configuration or lookups."
    )
    label: str = Field(
        description="Human-readable name shown beside this resource or choice."
    )
    value_type: str = Field(
        description="Type expected when evaluating or storing this value."
    )
    description: Optional[str] = Field(
        default=None,
        description="Human-readable explanation displayed with this resource in the catalog or dashboard.",
    )
    required: Optional[bool] = Field(
        default=None,
        description="Whether the user must supply this input or property to finish setup or execution.",
    )
    secret: Optional[SecretEnum] = Field(default=None, description="* `False` - False")
    options_supported: Optional[bool] = Field(
        default=None,
        description="Whether the provider supports looking up choices for this property.",
    )
    reload_on_change: Optional[bool] = Field(
        default=None,
        description="Whether changing this property requires reloading its dependent configuration or options.",
    )
    runtime_override_supported: Optional[bool] = Field(
        default=None,
        description="Whether this capability property can be supplied by a run-time value source.",
    )
