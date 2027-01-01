from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .match_source_type_enum import MatchSourceTypeEnum


class MatchSource(BaseModel):
    """Page field, collection column or supplied fact identity.

    :param type: * `field` - field * `column` - column * `fact` - fact
    :type type: MatchSourceTypeEnum
    :param page_ref: Page qualifying the field or column., defaults to None
    :type page_ref: str, optional
    :param ref: Exact observation on that page., defaults to None
    :type ref: str, optional
    :param collection_ref: Collection owning this column., defaults to None
    :type collection_ref: str, optional
    :param key: Supplied fact identity., defaults to None
    :type key: str, optional
    """

    type: MatchSourceTypeEnum = Field(
        description="* `field` - field * `column` - column * `fact` - fact"
    )
    page_ref: Optional[str] = Field(
        default=None, description="Page qualifying the field or column."
    )
    ref: Optional[str] = Field(
        default=None, description="Exact observation on that page."
    )
    collection_ref: Optional[str] = Field(
        default=None, description="Collection owning this column."
    )
    key: Optional[str] = Field(default=None, description="Supplied fact identity.")
