from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .type394enum import Type394Enum


class StrategyMergedAnalysisAddition(BaseModel):
    """Claim a workflow-owned key independently of any conversation.

    :param key: Stable machine-readable key referenced by related configuration or lookups.
    :type key: str
    :param type: * `string` - string * `number` - number * `boolean` - boolean * `json` - json
    :type type: Type394Enum
    :param value: Value supplied for this field, interpreted according to its declared type.
    :type value: Any
    """

    key: str = Field(
        description="Stable machine-readable key referenced by related configuration or lookups."
    )
    type: Type394Enum = Field(
        description="* `string` - string * `number` - number * `boolean` - boolean * `json` - json"
    )
    value: Optional[Any] = Field(
        description="Value supplied for this field, interpreted according to its declared type."
    )
