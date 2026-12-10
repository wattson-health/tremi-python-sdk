from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .native_connection_config_mode_enum import NativeConnectionConfigModeEnum
from .placement_enum import PlacementEnum
from .api_config_validator import ApiConfigValidator


class NativeConnectionConfig(BaseModel):
    """The provider determines which non-secret settings apply.

    :param origin: Required for HTTP. HTTPS scheme and host with optional port, without a path or query., defaults to None
    :type origin: str, optional
    :param mode: * `bearer` - bearer * `basic` - basic * `api_key` - api_key, defaults to None
    :type mode: NativeConnectionConfigModeEnum, optional
    :param username: Required for HTTP basic authentication., defaults to None
    :type username: str, optional
    :param placement: * `header` - header * `query` - query, defaults to None
    :type placement: PlacementEnum, optional
    :param name: Name of the HTTP header or query parameter in api_key mode., defaults to None
    :type name: str, optional
    :param api_root_url: Required for Autotask. HTTPS REST API root for the account's Autotask zone., defaults to None
    :type api_root_url: str, optional
    :param api_config: Validate the Strategy copy of the accepted Autotask API configuration., defaults to None
    :type api_config: ApiConfigValidator, optional
    """

    origin: Optional[str] = Field(
        default=None,
        description="Required for HTTP. HTTPS scheme and host with optional port, without a path or query.",
    )
    mode: Optional[NativeConnectionConfigModeEnum] = Field(
        default=None,
        description="* `bearer` - bearer * `basic` - basic * `api_key` - api_key",
    )
    username: Optional[str] = Field(
        default=None, description="Required for HTTP basic authentication."
    )
    placement: Optional[PlacementEnum] = Field(
        default=None, description="* `header` - header * `query` - query"
    )
    name: Optional[str] = Field(
        default=None,
        description="Name of the HTTP header or query parameter in api_key mode.",
    )
    api_root_url: Optional[str] = Field(
        default=None,
        description="Required for Autotask. HTTPS REST API root for the account's Autotask zone.",
    )
    api_config: Optional[ApiConfigValidator] = Field(
        default=None,
        description="Validate the Strategy copy of the accepted Autotask API configuration.",
    )
