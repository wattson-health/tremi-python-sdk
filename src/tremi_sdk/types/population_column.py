from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .column_source import ColumnSource


class PopulationColumn(BaseModel):
    """One association for the whole collection.

    :param key: Input key mapped to this column.
    :type key: str
    :param source: Column identity anchored to its owning collection and page.
    :type source: ColumnSource
    :param uncertain: Whether this offer requires closer review.
    :type uncertain: bool
    :param reason: Explanation when supplied., defaults to None
    :type reason: str, optional
    :param saved: User-facing indication of a confirmed relationship., defaults to None
    :type saved: bool, optional
    """

    key: str = Field(description="Input key mapped to this column.")
    source: ColumnSource = Field(
        description="Column identity anchored to its owning collection and page."
    )
    uncertain: bool = Field(description="Whether this offer requires closer review.")
    reason: Optional[str] = Field(
        default=None, description="Explanation when supplied."
    )
    saved: Optional[bool] = Field(
        default=None, description="User-facing indication of a confirmed relationship."
    )
