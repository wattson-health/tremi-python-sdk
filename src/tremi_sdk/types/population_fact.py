from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class PopulationFact(BaseModel):
    """A supplied fact descriptor without its browser-private value.

    :param key: Unique supplied fact identity.
    :type key: str
    :param label: Approved human-readable fact label.
    :type label: str
    :param row_ref: Exact owning form row for a record-specific fact. Unqualified facts can only be used on a non-record form., defaults to None
    :type row_ref: str, optional
    """

    key: str = Field(description="Unique supplied fact identity.")
    label: str = Field(description="Approved human-readable fact label.")
    row_ref: Optional[str] = Field(
        default=None,
        description="Exact owning form row for a record-specific fact. Unqualified facts can only be used on a non-record form.",
    )
