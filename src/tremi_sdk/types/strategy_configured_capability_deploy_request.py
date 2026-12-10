from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class StrategyConfiguredCapabilityDeployRequest(BaseModel):
    """Pin activation to the capability version the user reviewed. Workflow dependency versions belong to workflow activation, not deployment of one capability. Omission preserves the existing unversioned deployment API.

    :param expected_version: Version of the configured capability you reviewed. Supply it to stop deployment if another edit has changed the settings., defaults to None
    :type expected_version: int, optional
    """

    expected_version: Optional[int] = Field(
        default=None,
        description="Version of the configured capability you reviewed. Supply it to stop deployment if another edit has changed the settings.",
    )
