from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ColumnSourceType = typing.Union[typing.Literal["column"], typing.Any]


class ColumnSource(BaseModel):
    """Column identity anchored to its owning collection and page.

    :param page_ref: Included page reference.
    :type page_ref: str
    :param ref: Local reference on the specified page.
    :type ref: str
    :param type: Collection column source.
    :type type: ColumnSourceType
    :param collection_ref: Owning collection on the supplied page.
    :type collection_ref: str
    """

    page_ref: str = Field(description="Included page reference.")
    ref: str = Field(description="Local reference on the specified page.")
    type: ColumnSourceType = Field(
        default="column", description="Collection column source."
    )
    collection_ref: str = Field(description="Owning collection on the supplied page.")
