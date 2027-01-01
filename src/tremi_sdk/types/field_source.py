from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

FieldSourceType = typing.Union[typing.Literal["field"], typing.Any]


class FieldSource(BaseModel):
    """One page-qualified source field.

    :param page_ref: Included page reference.
    :type page_ref: str
    :param ref: Local reference on the specified page.
    :type ref: str
    :param type: Page field source.
    :type type: FieldSourceType
    """

    page_ref: str = Field(description="Included page reference.")
    ref: str = Field(description="Local reference on the specified page.")
    type: FieldSourceType = Field(default="field", description="Page field source.")
