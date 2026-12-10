from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .status082enum import Status082Enum


class PatchedPublicAutomationMetadata(BaseModel):
    """Edit display metadata without changing the published executable configuration.

    :param id: Stable UUID for this Strategy resource., defaults to None
    :type id: str, optional
    :param name: Organization-visible name for this Strategy blueprint., defaults to None
    :type name: str, optional
    :param description: Optional explanation of the objective and intended use., defaults to None
    :type description: str, optional
    :param status: * `draft` - Draft * `activating` - Activating * `enabled` - Enabled * `activation_failed` - Activation failed * `archived` - Archived, defaults to None
    :type status: Status082Enum, optional
    :param version: Monotonic executable-config version managed by StrategyManager., defaults to None
    :type version: int, optional
    """

    id: Optional[str] = Field(
        default=None, description="Stable UUID for this Strategy resource."
    )
    name: Optional[str] = Field(
        default=None,
        description="Organization-visible name for this Strategy blueprint.",
    )
    description: Optional[str] = Field(
        default=None,
        description="Optional explanation of the objective and intended use.",
    )
    status: Optional[Status082Enum] = Field(
        default=None,
        description="* `draft` - Draft * `activating` - Activating * `enabled` - Enabled * `activation_failed` - Activation failed * `archived` - Archived",
    )
    version: Optional[int] = Field(
        default=None,
        description="Monotonic executable-config version managed by StrategyManager.",
    )
