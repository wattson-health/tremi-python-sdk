from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .time_unit_enum import TimeUnitEnum

StrategyActionDelaySchemaName = typing.Union[
    typing.Literal["Delay before action"], typing.Any
]


class StrategyActionDelaySchema(BaseModel):
    """Minimum wait from action eligibility, independent of retry backoff. A fixed representability guard applies to snapshots. The deployment's tighter business limit is checked separately at authoring and activation boundaries, so changing it does not invalidate already accepted runs.

    :param name: Display name used to identify the selected resource to a person., defaults to None
    :type name: StrategyActionDelaySchemaName, optional
    :param value: Duration to wait before the action is eligible. Interpret the amount in the supplied unit.
    :type value: int
    :param unit: unit, defaults to None
    :type unit: TimeUnitEnum, optional
    """

    name: Optional[StrategyActionDelaySchemaName] = Field(
        default=None,
        description="Display name used to identify the selected resource to a person.",
    )
    value: int = Field(
        description="Duration to wait before the action is eligible. Interpret the amount in the supplied unit."
    )
    unit: Optional[TimeUnitEnum] = Field(default=None)
