from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class StrategyBusinessHoursWindowSchema(BaseModel):
    """Represent one local-time interval during which pursuit may begin. Fields: start: Inclusive local start time. end: Exclusive local end time on the same day.

    :param start: Beginning of the local availability window.
    :type start: str
    :param end: End of the local availability window.
    :type end: str
    """

    start: str = Field(description="Beginning of the local availability window.")
    end: str = Field(description="End of the local availability window.")
