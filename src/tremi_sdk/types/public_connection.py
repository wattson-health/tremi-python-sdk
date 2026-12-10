from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .provider_enum import ProviderEnum
from .environment_enum import EnvironmentEnum
from .public_connection_status_enum import PublicConnectionStatusEnum


class PublicConnection(BaseModel):
    """Expose connection references, validation state and supported callback addresses.

    :param id: Stable UUID for this Strategy resource., defaults to None
    :type id: str, optional
    :param name: Organization-visible name distinguishing this provider account., defaults to None
    :type name: str, optional
    :param provider: * `autotask` - Autotask * `http` - HTTP request * `pipedream` - Pipedream * `retell` - Retell * `sendgrid` - SendGrid * `twilio` - Twilio
    :type provider: ProviderEnum
    :param environment: * `production` - Production * `test` - Test
    :type environment: EnvironmentEnum
    :param status: * `pending` - Pending * `active` - Active * `error` - Error * `disabled` - Disabled * `archived` - Archived
    :type status: PublicConnectionStatusEnum
    :param external_app_key: Provider-stable application identifier, when applicable., defaults to None
    :type external_app_key: str, optional
    :param external_app_name: Frozen display name for the connected provider application., defaults to None
    :type external_app_name: str, optional
    :param external_account_id: Provider-stable account identifier for this authorization., defaults to None
    :type external_account_id: str, optional
    :param validated_at: When Wattson most recently validated this connection., defaults to None
    :type validated_at: str, optional
    :param error_code: Stable non-secret code for the latest connection error., defaults to None
    :type error_code: str, optional
    :param webhook_url: Callback URL to register in Twilio or Retell so incoming events reach this connection. Null for providers without this callback., defaults to None
    :type webhook_url: str, optional
    """

    id: Optional[str] = Field(
        default=None, description="Stable UUID for this Strategy resource."
    )
    name: Optional[str] = Field(
        default=None,
        description="Organization-visible name distinguishing this provider account.",
    )
    provider: ProviderEnum = Field(
        description="* `autotask` - Autotask * `http` - HTTP request * `pipedream` - Pipedream * `retell` - Retell * `sendgrid` - SendGrid * `twilio` - Twilio"
    )
    environment: EnvironmentEnum = Field(
        description="* `production` - Production * `test` - Test"
    )
    status: PublicConnectionStatusEnum = Field(
        description="* `pending` - Pending * `active` - Active * `error` - Error * `disabled` - Disabled * `archived` - Archived"
    )
    external_app_key: Optional[str] = Field(
        default=None,
        description="Provider-stable application identifier, when applicable.",
    )
    external_app_name: Optional[str] = Field(
        default=None,
        description="Frozen display name for the connected provider application.",
    )
    external_account_id: Optional[str] = Field(
        default=None,
        description="Provider-stable account identifier for this authorization.",
    )
    validated_at: Optional[str] = Field(
        default=None,
        description="When Wattson most recently validated this connection.",
    )
    error_code: Optional[str] = Field(
        default=None,
        description="Stable non-secret code for the latest connection error.",
    )
    webhook_url: Optional[str] = Field(
        default=None,
        description="Callback URL to register in Twilio or Retell so incoming events reach this connection. Null for providers without this callback.",
    )
