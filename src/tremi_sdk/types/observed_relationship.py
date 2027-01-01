from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .ai_field_role_enum import AiFieldRoleEnum


class ObservedRelationship(BaseModel):
    """A host-confirmed mapping from a durable field identity to a captured observation.

    :param page_ref: Request-local page reference.
    :type page_ref: str
    :param ref: Node reference within that page.
    :type ref: str
    :param saved_ref: Durable structural identity recovered from this observation.
    :type saved_ref: str
    :param role: * `source` - source * `destination` - destination
    :type role: AiFieldRoleEnum
    """

    page_ref: str = Field(description="Request-local page reference.")
    ref: str = Field(description="Node reference within that page.")
    saved_ref: str = Field(
        description="Durable structural identity recovered from this observation."
    )
    role: AiFieldRoleEnum = Field(
        description="* `source` - source * `destination` - destination"
    )
