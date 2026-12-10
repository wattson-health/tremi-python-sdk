from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .public_connection_create_provider_enum import PublicConnectionCreateProviderEnum
from .environment_enum import EnvironmentEnum
from .native_connection_config import NativeConnectionConfig


class PublicConnectionCreate(BaseModel):
    """Create pending, directly managed connections from non-secret configuration.

    :param name: Organization-visible name distinguishing this provider account.
    :type name: str
    :param provider: * `autotask` - Autotask * `http` - HTTP request * `retell` - Retell * `sendgrid` - SendGrid * `twilio` - Twilio
    :type provider: PublicConnectionCreateProviderEnum
    :param environment: * `production` - Production * `test` - Test, defaults to None
    :type environment: EnvironmentEnum, optional
    :param external_account_id: Provider account identity. For Twilio, supply the Account SID. For Autotask, supply the API username. Retell, SendGrid, and HTTP can generate a local connection identity when this field is omitted., defaults to None
    :type external_account_id: str, optional
    :param external_app_key: For Autotask, the API user's integration tracking identifier. Set the API user's secret separately using the connection credential endpoint., defaults to None
    :type external_app_key: str, optional
    :param config: The provider determines which non-secret settings apply., defaults to None
    :type config: NativeConnectionConfig, optional
    """

    name: str = Field(
        description="Organization-visible name distinguishing this provider account."
    )
    provider: PublicConnectionCreateProviderEnum = Field(
        description="* `autotask` - Autotask * `http` - HTTP request * `retell` - Retell * `sendgrid` - SendGrid * `twilio` - Twilio"
    )
    environment: Optional[EnvironmentEnum] = Field(
        default=None, description="* `production` - Production * `test` - Test"
    )
    external_account_id: Optional[str] = Field(
        default=None,
        description="Provider account identity. For Twilio, supply the Account SID. For Autotask, supply the API username. Retell, SendGrid, and HTTP can generate a local connection identity when this field is omitted.",
    )
    external_app_key: Optional[str] = Field(
        default=None,
        description="For Autotask, the API user's integration tracking identifier. Set the API user's secret separately using the connection credential endpoint.",
    )
    config: Optional[NativeConnectionConfig] = Field(
        default=None,
        description="The provider determines which non-secret settings apply.",
    )
