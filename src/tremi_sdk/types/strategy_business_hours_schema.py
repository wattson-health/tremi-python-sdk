from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .strategy_business_hours_day_schema import StrategyBusinessHoursDaySchema


class StrategyBusinessHoursSchema(BaseModel):
    """Interpret weekly windows and excluded dates in a fixed IANA timezone.

    :param weekly_schedule: Recurring availability windows by day of the week.
    :type weekly_schedule: List[StrategyBusinessHoursDaySchema]
    :param excluded_dates: Local calendar dates on which outreach is unavailable., defaults to None
    :type excluded_dates: List[str], optional
    :param timezone: IANA timezone used to interpret local dates and times.
    :type timezone: str
    """

    weekly_schedule: List[StrategyBusinessHoursDaySchema] = Field(
        description="Recurring availability windows by day of the week."
    )
    excluded_dates: Optional[List[str]] = Field(
        default=None,
        description="Local calendar dates on which outreach is unavailable.",
    )
    timezone: str = Field(
        description="IANA timezone used to interpret local dates and times."
    )
