from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

StrategyLiteralActionValueSourceSchemaType = typing.Union[
    typing.Literal["literal"], typing.Any
]


class StrategyLiteralActionValueSourceSchema(BaseModel):
    """Populate an action property with a frozen JSON-compatible literal. Fields: type: Value-source discriminator; always ``literal``. value: Literal value captured in the versioned Strategy config.

    :param type: Value-source discriminator. Always `literal`., defaults to None
    :type type: StrategyLiteralActionValueSourceSchemaType, optional
    :param value: value
    :type value: Any
    """

    type: Optional[StrategyLiteralActionValueSourceSchemaType] = Field(
        default=None, description="Value-source discriminator. Always `literal`."
    )
    value: Any
