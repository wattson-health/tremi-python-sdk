from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class StrategySchedulingSchema(BaseModel):
    """Select an optional datetime input and the first-outreach hours policy. The override bypasses business and contact hours for the first scheduled outreach only. Subsequent steps always use the normal cadence and hours. Fields: scheduled_at_input: Declared datetime input whose normalized value supplies the first-outreach target. None leaves scheduling to the direct request. override_business_hours: Honor the requested first time even outside both business and contact hours; defaults to respecting those restrictions.

    :param scheduled_at_input: Name of the automation input that can set the first outreach time., defaults to None
    :type scheduled_at_input: str, optional
    :param override_business_hours: Whether the specific action is permitted to start outside normal business hours., defaults to None
    :type override_business_hours: bool, optional
    """

    scheduled_at_input: Optional[str] = Field(
        default=None,
        description="Name of the automation input that can set the first outreach time.",
    )
    override_business_hours: Optional[bool] = Field(
        default=None,
        description="Whether the specific action is permitted to start outside normal business hours.",
    )
