from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .source_reference_type_enum import SourceReferenceTypeEnum


class SourceReference(BaseModel):
    """A field or supplied fact as the source of a form input.

    :param type: * `field` - field * `fact` - fact
    :type type: SourceReferenceTypeEnum
    :param page_ref: Page containing the field source., defaults to None
    :type page_ref: str, optional
    :param ref: Exact request-local field on the page., defaults to None
    :type ref: str, optional
    :param key: Supplied fact identity., defaults to None
    :type key: str, optional
    """

    type: SourceReferenceTypeEnum = Field(
        description="* `field` - field * `fact` - fact"
    )
    page_ref: Optional[str] = Field(
        default=None, description="Page containing the field source."
    )
    ref: Optional[str] = Field(
        default=None, description="Exact request-local field on the page."
    )
    key: Optional[str] = Field(default=None, description="Supplied fact identity.")
