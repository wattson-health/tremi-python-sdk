from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ConfigurationPublisher(BaseModel):
    """Minimal same-organization author identity, without email or role data.

    :param id: User ID of the organization member credited with this change.
    :type id: str
    :param name: Display name of the organization member credited with this change.
    :type name: str
    """

    id: str = Field(
        description="User ID of the organization member credited with this change."
    )
    name: str = Field(
        description="Display name of the organization member credited with this change."
    )
