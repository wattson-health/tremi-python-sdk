from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class NewInput(BaseModel):
    """A proposed reusable placeholder.

    :param key: Unique placeholder key.
    :type key: str
    :param label: Input label.
    :type label: str
    :param description: Input help text.
    :type description: str
    """

    key: str = Field(description="Unique placeholder key.")
    label: str = Field(description="Input label.")
    description: str = Field(description="Input help text.")
