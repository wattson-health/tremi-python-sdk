from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .access_key_identity import AccessKeyIdentity
from .public_deployment import PublicDeployment


class PublicOrganization(BaseModel):
    """Identify the organization authorized by this request.

    :param id: Stable identifier of the organization that owns the API key.
    :type id: str
    :param name: Display name configured by the organization.
    :type name: str
    :param timezone: Stored time zone name the organization uses for local time, such as US/Eastern.
    :type timezone: str
    :param access_key: Describe the key used on the request without exposing its credential.
    :type access_key: AccessKeyIdentity
    :param environment: Expose the deployment and its app URL for links into hosted Tremi.
    :type environment: PublicDeployment
    """

    id: str = Field(
        description="Stable identifier of the organization that owns the API key."
    )
    name: str = Field(description="Display name configured by the organization.")
    timezone: str = Field(
        description="Stored time zone name the organization uses for local time, such as US/Eastern."
    )
    access_key: AccessKeyIdentity = Field(
        description="Describe the key used on the request without exposing its credential."
    )
    environment: PublicDeployment = Field(
        description="Expose the deployment and its app URL for links into hosted Tremi."
    )
