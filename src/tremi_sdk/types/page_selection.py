from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class PageSelection(BaseModel):
    """Selected rendered text and its optional source.

    :param text: Exact selected text.
    :type text: str
    :param ref: Node containing the selection, if known., defaults to None
    :type ref: str, optional
    """

    text: str = Field(description="Exact selected text.")
    ref: Optional[str] = Field(
        default=None, description="Node containing the selection, if known."
    )
