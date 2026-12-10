from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .strategy_weekday_enum import StrategyWeekdayEnum
from .strategy_business_hours_window_schema import StrategyBusinessHoursWindowSchema


class StrategyBusinessHoursDaySchema(BaseModel):
    """Group non-overlapping pursuit windows for one weekday. Fields: day: Weekday interpreted in the parent schedule's timezone. windows: One or more local-time windows ordered during normalization.

    :param day: Canonical weekday values used by business-hours schedules.
    :type day: StrategyWeekdayEnum
    :param windows: Allowed local time windows for this schedule.
    :type windows: List[StrategyBusinessHoursWindowSchema]
    """

    day: StrategyWeekdayEnum = Field(
        description="Canonical weekday values used by business-hours schedules."
    )
    windows: List[StrategyBusinessHoursWindowSchema] = Field(
        description="Allowed local time windows for this schedule."
    )
