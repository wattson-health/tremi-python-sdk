from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class RecipeSlotOption(BaseModel):
    """A non-secret organization-owned resource choice.

    :param value: Value supplied for this field, interpreted according to its declared type.
    :type value: str
    :param label: Human-readable name shown beside this resource or choice.
    :type label: str
    """

    value: str = Field(
        description="Value supplied for this field, interpreted according to its declared type."
    )
    label: str = Field(
        description="Human-readable name shown beside this resource or choice."
    )
