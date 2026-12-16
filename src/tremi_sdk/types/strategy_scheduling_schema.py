from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class StrategySchedulingSchema(BaseModel):
    """Select an optional datetime input and the first-outreach hours policy. The override bypasses business and contact hours for the first scheduled outreach only. Subsequent steps always use the normal cadence and hours. Fields: scheduled_at_input: Declared datetime input whose normalized value supplies the first-outreach target. None leaves scheduling to the direct request. override_business_hours: Honor the requested first time even outside both business and contact hours; defaults to respecting those restrictions.

    :param scheduled_at_input: Declare which datetime input supplies the first outreach time. Omit to allow direct scheduling through the run request., defaults to None
    :type scheduled_at_input: str, optional
    :param override_business_hours: Allow the first explicitly scheduled outreach to start outside business and contact hours. Later outreach follows its normal hours. Defaults to false., defaults to None
    :type override_business_hours: bool, optional
    """

    scheduled_at_input: Optional[str] = Field(
        default=None,
        description="Declare which datetime input supplies the first outreach time. Omit to allow direct scheduling through the run request.",
    )
    override_business_hours: Optional[bool] = Field(
        default=None,
        description="Allow the first explicitly scheduled outreach to start outside business and contact hours. Later outreach follows its normal hours. Defaults to false.",
    )
