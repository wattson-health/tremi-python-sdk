from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AiAvailability(BaseModel):
    """Client-safe availability for one product operation.

    :param operation: Stable managed operation ID.
    :type operation: str
    :param capability: Product capability owning the operation.
    :type capability: str
    :param available: Whether the operation is enabled and the provider is configured.
    :type available: bool
    """

    operation: str = Field(description="Stable managed operation ID.")
    capability: str = Field(description="Product capability owning the operation.")
    available: bool = Field(
        description="Whether the operation is enabled and the provider is configured."
    )
