from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class PatchedPublicAutomationMetadataRequest(BaseModel):
    """Describe the name and description an integration can edit on an automation.

    :param name: Organization-visible name for this Strategy blueprint., defaults to None
    :type name: str, optional
    :param description: Optional explanation of the objective and intended use., defaults to None
    :type description: str, optional
    """

    name: Optional[str] = Field(
        default=None,
        description="Organization-visible name for this Strategy blueprint.",
    )
    description: Optional[str] = Field(
        default=None,
        description="Optional explanation of the objective and intended use.",
    )
