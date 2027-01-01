from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class MappingAutomation(BaseModel):
    """Use published, authorized saved relationships for the selected automation.

    :param automation_id: Automation owning saved relationships and any selected run evidence.
    :type automation_id: str
    """

    automation_id: str = Field(
        description="Automation owning saved relationships and any selected run evidence."
    )
