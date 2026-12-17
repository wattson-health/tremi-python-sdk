from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .strategy_cancellation_condition_schema_type_enum import (
    StrategyCancellationConditionSchemaTypeEnum,
)
from .strategy_cancellation_condition_schema_mode_enum import (
    StrategyCancellationConditionSchemaModeEnum,
)


class StrategyCancellationConditionSchema(BaseModel):
    """Interrupt an earlier workflow when a correlated incoming conversation arrives. Match the organization and customer phone number pair on an eligible Call, Chat or SMS sender or this run's incoming number. Receipt mode needs no prior outreach or default incoming automation. Pause mode waits for admission of an assigned incoming workflow before canceling.

    :param type: type, defaults to None
    :type type: StrategyCancellationConditionSchemaTypeEnum, optional
    :param mode: mode, defaults to None
    :type mode: StrategyCancellationConditionSchemaModeEnum, optional
    """

    type: Optional[StrategyCancellationConditionSchemaTypeEnum] = Field(default=None)
    mode: Optional[StrategyCancellationConditionSchemaModeEnum] = Field(default=None)
