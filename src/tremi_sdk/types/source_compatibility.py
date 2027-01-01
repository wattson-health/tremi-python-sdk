from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .source_reference import SourceReference
from .state75a_enum import State75aEnum
from .conversions_enum import ConversionsEnum


class SourceCompatibility(BaseModel):
    """Report type validity, absence and equality without transporting record values.

    :param key: Requested input key.
    :type key: str
    :param source: A field or supplied fact as the source of a form input.
    :type source: SourceReference
    :param state: * `compatible` - compatible * `missing` - missing * `invalid` - invalid * `unavailable` - unavailable
    :type state: State75aEnum
    :param equality: Opaque equivalence class within one row and input, never a value or durable hash., defaults to None
    :type equality: str, optional
    :param conversions: Closed name-part conversions available on this source., defaults to None
    :type conversions: List[ConversionsEnum], optional
    """

    key: str = Field(description="Requested input key.")
    source: SourceReference = Field(
        description="A field or supplied fact as the source of a form input."
    )
    state: State75aEnum = Field(
        description="* `compatible` - compatible * `missing` - missing * `invalid` - invalid * `unavailable` - unavailable"
    )
    equality: Optional[str] = Field(
        default=None,
        description="Opaque equivalence class within one row and input, never a value or durable hash.",
    )
    conversions: Optional[List[ConversionsEnum]] = Field(
        default=None,
        description="Closed name-part conversions available on this source.",
    )
