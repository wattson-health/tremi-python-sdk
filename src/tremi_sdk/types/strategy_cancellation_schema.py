from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .strategy_cancellation_condition_schema import StrategyCancellationConditionSchema


class StrategyCancellationSchema(BaseModel):
    """Opt-in alternatives for stopping the entire workflow, including its actions.

    :param conditions: Rules for canceling the whole workflow and future actions on an eligible incoming Call or Chat. An SMS sender can identify the organization number, but an incoming SMS does not trigger cancellation., defaults to None
    :type conditions: List[StrategyCancellationConditionSchema], optional
    """

    conditions: Optional[List[StrategyCancellationConditionSchema]] = Field(
        default=None,
        description="Rules for canceling the whole workflow and future actions on an eligible incoming Call or Chat. An SMS sender can identify the organization number, but an incoming SMS does not trigger cancellation.",
    )
