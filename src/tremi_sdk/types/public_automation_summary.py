from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel
from .status082enum import Status082Enum


class PublicAutomationSummary(BaseModel):
    """Expose a compact automation summary across all lifecycle statuses.

    :param id: Stable UUID for this Strategy resource., defaults to None
    :type id: str, optional
    :param name: Organization-visible name for this Strategy blueprint., defaults to None
    :type name: str, optional
    :param description: Optional explanation of the objective and intended use., defaults to None
    :type description: str, optional
    :param metadata: Current caller-owned values shared with workspace readers, independent of publication., defaults to None
    :type metadata: Dict[str, Any], optional
    :param version: Report the runnable version when a publication exists., defaults to None
    :type version: int, optional
    :param status: * `draft` - Draft * `activating` - Activating * `enabled` - Enabled * `activation_failed` - Activation failed * `archived` - Archived
    :type status: Status082Enum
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
    metadata: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Current caller-owned values shared with workspace readers, independent of publication.",
    )
    version: Optional[int] = Field(
        default=None,
        description="Report the runnable version when a publication exists.",
    )
    status: Status082Enum = Field(
        description="* `draft` - Draft * `activating` - Activating * `enabled` - Enabled * `activation_failed` - Activation failed * `archived` - Archived"
    )
