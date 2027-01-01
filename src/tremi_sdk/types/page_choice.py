from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel

# Union type for PageChoiceValue
# Pydantic will attempt to validate against each type in order
PageChoiceValue = Union[str, float, bool]
# TypeAdapter for runtime validation of PageChoiceValue
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PageChoiceValue_adapter = TypeAdapter(PageChoiceValue)


class PageChoice(BaseModel):
    """One available choice, in rendered order.

    :param label: Visible option text.
    :type label: str
    :param value: Exact option value.
    :type value: PageChoiceValue
    :param selected: Whether selected, if observed., defaults to None
    :type selected: bool, optional
    :param disabled: Whether unavailable, if observed., defaults to None
    :type disabled: bool, optional
    """

    label: str = Field(description="Visible option text.")
    value: PageChoiceValue = Field(description="Exact option value.")
    selected: Optional[bool] = Field(
        default=None, description="Whether selected, if observed."
    )
    disabled: Optional[bool] = Field(
        default=None, description="Whether unavailable, if observed."
    )
