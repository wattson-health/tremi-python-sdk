from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class Recommendation(BaseModel):
    """A relevant existing automation.

    :param automation_id: Available automation ID from the workspace catalog.
    :type automation_id: str
    :param reason: Why this automation fits the goal or evidence.
    :type reason: str
    """

    automation_id: str = Field(
        description="Available automation ID from the workspace catalog."
    )
    reason: str = Field(description="Why this automation fits the goal or evidence.")
