from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .field_source import FieldSource
from .fact_source import FactSource
from .column_source import ColumnSource


# fernMode variant type for a shared-component member of OperationMatchSource
class OperationMatchSource_Field(FieldSource):
    pass


# fernMode variant type for a shared-component member of OperationMatchSource
class OperationMatchSource_Fact(FactSource):
    pass


# fernMode variant type for a shared-component member of OperationMatchSource
class OperationMatchSource_Column(ColumnSource):
    pass


# Union type for OperationMatchSource
# Pydantic will attempt to validate against each type in order
OperationMatchSource = Union[FieldSource, FactSource, ColumnSource]
# TypeAdapter for runtime validation of OperationMatchSource
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

OperationMatchSource_adapter = TypeAdapter(OperationMatchSource)


class OperationMatch(BaseModel):
    """One exact source association for a requested input key.

    :param key: Requested input key.
    :type key: str
    :param source: Page-qualified or explicitly supplied source.
    :type source: OperationMatchSource
    :param reason: Why this source fits.
    :type reason: str
    :param uncertain: Whether the match needs an explicit review.
    :type uncertain: bool
    """

    key: str = Field(description="Requested input key.")
    source: OperationMatchSource = Field(
        description="Page-qualified or explicitly supplied source."
    )
    reason: str = Field(description="Why this source fits.")
    uncertain: bool = Field(description="Whether the match needs an explicit review.")
