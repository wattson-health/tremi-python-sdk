from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class BusinessFact(BaseModel):
    """An explicitly provided piece of business context.

    :param key: Caller-defined fact identity, unique within the case.
    :type key: str
    :param value: Supplied business value. Empty text is distinct from omission.
    :type value: str
    """

    key: str = Field(
        description="Caller-defined fact identity, unique within the case."
    )
    value: str = Field(
        description="Supplied business value. Empty text is distinct from omission."
    )
