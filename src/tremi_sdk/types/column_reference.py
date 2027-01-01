from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .column_reference_type_enum import ColumnReferenceTypeEnum


class ColumnReference(BaseModel):
    """A header or a structural representative in an exact collection.

    :param page_ref: Request-local page reference.
    :type page_ref: str
    :param ref: Node reference within that page.
    :type ref: str
    :param type: * `column` - column
    :type type: ColumnReferenceTypeEnum
    :param collection_ref: Collection owning the selected column.
    :type collection_ref: str
    """

    page_ref: str = Field(description="Request-local page reference.")
    ref: str = Field(description="Node reference within that page.")
    type: ColumnReferenceTypeEnum = Field(
        default="column", description="* `column` - column"
    )
    collection_ref: str = Field(description="Collection owning the selected column.")
