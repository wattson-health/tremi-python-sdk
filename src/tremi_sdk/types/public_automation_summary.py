from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .status082enum import Status082Enum
from .public_automation_input import PublicAutomationInput


class PublicAutomationSummary(BaseModel):
    """Expose current metadata and published inputs across all lifecycle statuses.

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
    :param published_version: Selected publication number, including when disabled. Null means no publication., defaults to None
    :type published_version: int, optional
    :param inputs: Published run inputs in declaration order. Empty for zero inputs or no publication., defaults to None
    :type inputs: List[PublicAutomationInput], optional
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
    published_version: Optional[int] = Field(
        default=None,
        description="Selected publication number, including when disabled. Null means no publication.",
    )
    inputs: Optional[List[PublicAutomationInput]] = Field(
        default=None,
        description="Published run inputs in declaration order. Empty for zero inputs or no publication.",
    )
