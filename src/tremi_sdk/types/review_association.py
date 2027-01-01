from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .ai_field_role_enum import AiFieldRoleEnum
from .channel690enum import Channel690Enum


class ReviewAssociation(BaseModel):
    """One proposed or manually confirmed field relationship in the normalized draft.

    :param page_ref: Request-local page reference.
    :type page_ref: str
    :param ref: Node reference within that page.
    :type ref: str
    :param role: * `source` - source * `destination` - destination
    :type role: AiFieldRoleEnum
    :param key: Reusable workflow input or extraction key.
    :type key: str
    :param channel: channel, defaults to None
    :type channel: Channel690Enum, optional
    """

    page_ref: str = Field(description="Request-local page reference.")
    ref: str = Field(description="Node reference within that page.")
    role: AiFieldRoleEnum = Field(
        description="* `source` - source * `destination` - destination"
    )
    key: str = Field(description="Reusable workflow input or extraction key.")
    channel: Optional[Channel690Enum] = Field(default=None)
