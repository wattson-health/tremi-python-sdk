from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AnalysisAutomation(BaseModel):
    """Authorize evidence belonging to this exact automation.

    :param automation_id: Automation whose run history may be inspected.
    :type automation_id: str
    """

    automation_id: str = Field(
        description="Automation whose run history may be inspected."
    )
