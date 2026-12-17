from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .time_unit_enum import TimeUnitEnum

StrategyCompletionTimeoutSchemaName = typing.Union[
    typing.Literal["Completion timeout"], typing.Any
]


class StrategyCompletionTimeoutSchema(BaseModel):
    """Reuse Communication's duration shape for a positive completion timeout.

    :param name: Display name used to identify the selected resource to a person., defaults to None
    :type name: StrategyCompletionTimeoutSchemaName, optional
    :param value: Maximum duration before the run times out, in the supplied unit. Counts from acceptance or from the effective first dispatch time if the run is scheduled.
    :type value: int
    :param unit: unit, defaults to None
    :type unit: TimeUnitEnum, optional
    """

    name: Optional[StrategyCompletionTimeoutSchemaName] = Field(
        default=None,
        description="Display name used to identify the selected resource to a person.",
    )
    value: int = Field(
        description="Maximum duration before the run times out, in the supplied unit. Counts from acceptance or from the effective first dispatch time if the run is scheduled."
    )
    unit: Optional[TimeUnitEnum] = Field(default=None)
