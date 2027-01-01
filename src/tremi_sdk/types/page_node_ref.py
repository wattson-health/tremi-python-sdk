from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class PageNodeRef(BaseModel):
    """One observed node, qualified by its page even in a single-page collection.

    :param page_ref: Request-local page reference.
    :type page_ref: str
    :param ref: Node reference within that page.
    :type ref: str
    """

    page_ref: str = Field(description="Request-local page reference.")
    ref: str = Field(description="Node reference within that page.")
