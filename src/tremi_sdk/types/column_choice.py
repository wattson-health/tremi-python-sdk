from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .column_reference import ColumnReference


class ColumnChoice(BaseModel):
    """A user-selected binding or deliberate clear for this collection.

    :param key: Input key affected by this choice.
    :type key: str
    :param source: Chosen column or null to clear the binding.
    :type source: ColumnReference
    """

    key: str = Field(description="Input key affected by this choice.")
    source: Optional[ColumnReference] = Field(
        description="Chosen column or null to clear the binding."
    )
