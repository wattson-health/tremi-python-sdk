from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class FieldHint(BaseModel):
    """A confirmed learned relationship shared only by explicit opt-in.

    :param key: Approved workflow field key.
    :type key: str
    :param label: Confirmed label only. Never include its mapped value.
    :type label: str
    """

    key: str = Field(description="Approved workflow field key.")
    label: str = Field(
        description="Confirmed label only. Never include its mapped value."
    )
