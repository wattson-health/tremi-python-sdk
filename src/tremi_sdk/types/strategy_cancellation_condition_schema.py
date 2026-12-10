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
    """Interrupt an earlier workflow when a correlated incoming conversation arrives. The receipt's default Strategy may differ from this workflow's Strategy. Pause mode waits for admission; receipt mode cancels even if admission fails.

    :param type: type, defaults to None
    :type type: StrategyCancellationConditionSchemaTypeEnum, optional
    :param mode: mode, defaults to None
    :type mode: StrategyCancellationConditionSchemaModeEnum, optional
    """

    type: Optional[StrategyCancellationConditionSchemaTypeEnum] = Field(default=None)
    mode: Optional[StrategyCancellationConditionSchemaModeEnum] = Field(default=None)
