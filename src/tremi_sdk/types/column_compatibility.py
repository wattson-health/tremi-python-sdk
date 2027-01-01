from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .column_reference import ColumnReference
from .state75a_enum import State75aEnum


class ColumnCompatibility(BaseModel):
    """Column-level type evidence without a per-row value matrix.

    :param key: Requested input key.
    :type key: str
    :param source: A header or a structural representative in an exact collection.
    :type source: ColumnReference
    :param state: * `compatible` - compatible * `missing` - missing * `invalid` - invalid * `unavailable` - unavailable
    :type state: State75aEnum
    :param relationship: Saved relationship key on the authorized automation. Supply with its saved structural reference., defaults to None
    :type relationship: str, optional
    :param saved_ref: Confirmed structural reference of this collection column., defaults to None
    :type saved_ref: str, optional
    """

    key: str = Field(description="Requested input key.")
    source: ColumnReference = Field(
        description="A header or a structural representative in an exact collection."
    )
    state: State75aEnum = Field(
        description="* `compatible` - compatible * `missing` - missing * `invalid` - invalid * `unavailable` - unavailable"
    )
    relationship: Optional[str] = Field(
        default=None,
        description="Saved relationship key on the authorized automation. Supply with its saved structural reference.",
    )
    saved_ref: Optional[str] = Field(
        default=None,
        description="Confirmed structural reference of this collection column.",
    )
