from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class Idea(BaseModel):
    """A new reusable automation idea.

    :param title: Short reusable workflow name.
    :type title: str
    :param goal: Business goal for authoring this automation.
    :type goal: str
    """

    title: str = Field(description="Short reusable workflow name.")
    goal: str = Field(description="Business goal for authoring this automation.")
