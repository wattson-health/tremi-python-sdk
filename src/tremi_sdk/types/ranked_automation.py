from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class RankedAutomation(BaseModel):
    """An eligible automation, pinned to its published form.

    :param automation_id: ID of an enabled, published workspace automation.
    :type automation_id: str
    :param published_version: Publication used when ranking this automation.
    :type published_version: int
    :param familiar: Whether the user has used or mapped this workflow here.
    :type familiar: bool
    """

    automation_id: str = Field(
        description="ID of an enabled, published workspace automation."
    )
    published_version: int = Field(
        description="Publication used when ranking this automation."
    )
    familiar: bool = Field(
        description="Whether the user has used or mapped this workflow here."
    )
