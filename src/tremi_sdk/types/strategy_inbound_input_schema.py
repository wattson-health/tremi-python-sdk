from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .strategy_inbound_input_schema_source_enum import (
    StrategyInboundInputSchemaSourceEnum,
)


class StrategyInboundInputSchema(BaseModel):
    """Supply a shared run input from authenticated incoming activity. Analysis values become available when the provider finishes the conversation. Literal values use the same type validation as manually supplied run inputs.

    :param source: source
    :type source: StrategyInboundInputSchemaSourceEnum
    :param parameter_key: Configured identifier of the analysis field to read., defaults to None
    :type parameter_key: str, optional
    :param value: Value supplied for this field, interpreted according to its declared type., defaults to None
    :type value: Any, optional
    """

    source: StrategyInboundInputSchemaSourceEnum
    parameter_key: Optional[str] = Field(
        default=None, description="Configured identifier of the analysis field to read."
    )
    value: Optional[Any] = Field(
        default=None,
        description="Value supplied for this field, interpreted according to its declared type.",
    )
