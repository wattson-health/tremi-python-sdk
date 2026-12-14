from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .tremi_environment_name_enum import TremiEnvironmentNameEnum


class PublicDeployment(BaseModel):
    """Expose the deployment and its app URL for links into hosted Tremi.

    :param name: * `local` - Local * `staging` - Staging * `production` - Production
    :type name: TremiEnvironmentNameEnum
    :param app_url: Canonical hosted Tremi frontend URL for links to resources in this deployment.
    :type app_url: str
    """

    name: TremiEnvironmentNameEnum = Field(
        description="* `local` - Local * `staging` - Staging * `production` - Production"
    )
    app_url: str = Field(
        description="Canonical hosted Tremi frontend URL for links to resources in this deployment."
    )
