from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class NodeReference(BaseModel):
    """A portable qualified observation reference.

    :param page_ref: Included page reference.
    :type page_ref: str
    :param ref: Local reference on the specified page.
    :type ref: str
    """

    page_ref: str = Field(description="Included page reference.")
    ref: str = Field(description="Local reference on the specified page.")
