from __future__ import annotations
import typing
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel

LiteralValueSourceType = typing.Union[typing.Literal["literal"], typing.Any]

# Union type for LiteralValueSourceValue
# Pydantic will attempt to validate against each type in order
LiteralValueSourceValue = Union[str, bool, int, float]
# TypeAdapter for runtime validation of LiteralValueSourceValue
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

LiteralValueSourceValue_adapter = TypeAdapter(LiteralValueSourceValue)


class LiteralValueSource(BaseModel):
    """Use an explicitly authored literal, including a literal null.

    :param type: Use the supplied constant.
    :type type: LiteralValueSourceType
    :param value: Exact scalar constant, including null.
    :type value: LiteralValueSourceValue
    """

    type: LiteralValueSourceType = Field(
        default="literal", description="Use the supplied constant."
    )
    value: Optional[LiteralValueSourceValue] = Field(
        description="Exact scalar constant, including null."
    )
