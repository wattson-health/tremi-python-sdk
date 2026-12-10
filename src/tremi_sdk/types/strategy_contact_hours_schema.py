from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .strategy_business_hours_day_schema import StrategyBusinessHoursDaySchema


class StrategyContactHoursSchema(BaseModel):
    """Interpret availability using a declared timezone input on each run. Fields: timezone_input: Key of a timezone input. An absent optional value skips this restriction; its configured default takes precedence over skipping.

    :param weekly_schedule: Recurring availability windows by day of the week.
    :type weekly_schedule: List[StrategyBusinessHoursDaySchema]
    :param excluded_dates: Local calendar dates on which outreach is unavailable., defaults to None
    :type excluded_dates: List[str], optional
    :param timezone_input: Key of the input used to find the contact's IANA timezone.
    :type timezone_input: str
    """

    weekly_schedule: List[StrategyBusinessHoursDaySchema] = Field(
        description="Recurring availability windows by day of the week."
    )
    excluded_dates: Optional[List[str]] = Field(
        default=None,
        description="Local calendar dates on which outreach is unavailable.",
    )
    timezone_input: str = Field(
        description="Key of the input used to find the contact's IANA timezone."
    )
