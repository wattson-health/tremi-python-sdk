from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class StrategyActionExecutionResumeRequest(BaseModel):
    """Identify the exact suspension hold selected for release.

    :param suspension_paused_at: The exact pause timestamp returned by Get an action execution.
    :type suspension_paused_at: str
    """

    suspension_paused_at: str = Field(
        description="The exact pause timestamp returned by Get an action execution."
    )
