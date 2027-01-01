from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class DiscoveredSource(BaseModel):
    """One available source for the records of a single collection.

    :param id: Identity unique within this collection.
    :type id: str
    :param label: Approved field label when available.
    :type label: str
    :param shareable: Whether the source is eligible for remote input matching.
    :type shareable: bool
    """

    id: str = Field(description="Identity unique within this collection.")
    label: Optional[str] = Field(description="Approved field label when available.")
    shareable: bool = Field(
        description="Whether the source is eligible for remote input matching."
    )
