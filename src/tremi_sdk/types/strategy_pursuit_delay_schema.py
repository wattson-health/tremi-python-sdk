from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .time_unit_enum import TimeUnitEnum

StrategyPursuitDelaySchemaName = typing.Union[
    typing.Literal["Delay from previous attempt"], typing.Any
]


class StrategyPursuitDelaySchema(BaseModel):
    """Reuse Communication's delay contract under a Strategy schema identity. A distinct class name prevents OpenAPI component-name collisions between Communication's DRF-generated serializer and Strategy's full Pydantic schema while preserving the exact validated field shape.

    :param name: Display name used to identify the selected resource to a person., defaults to None
    :type name: StrategyPursuitDelaySchemaName, optional
    :param value: Amount of time before the outreach step starts. Interpret the amount in the supplied unit., defaults to None
    :type value: int, optional
    :param unit: unit, defaults to None
    :type unit: TimeUnitEnum, optional
    """

    name: Optional[StrategyPursuitDelaySchemaName] = Field(
        default=None,
        description="Display name used to identify the selected resource to a person.",
    )
    value: Optional[int] = Field(
        default=None,
        description="Amount of time before the outreach step starts. Interpret the amount in the supplied unit.",
    )
    unit: Optional[TimeUnitEnum] = Field(default=None)
