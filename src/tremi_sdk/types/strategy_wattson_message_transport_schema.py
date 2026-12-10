from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

StrategyWattsonMessageTransportSchemaProvider = typing.Union[
    typing.Literal["wattson"], typing.Any
]


class StrategyWattsonMessageTransportSchema(BaseModel):
    """Use Tremi's SMS transport even when a connected provider shares its number.

    :param provider: Integration that owns the selected app, account or component., defaults to None
    :type provider: StrategyWattsonMessageTransportSchemaProvider, optional
    """

    provider: Optional[StrategyWattsonMessageTransportSchemaProvider] = Field(
        default=None,
        description="Integration that owns the selected app, account or component.",
    )
