from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class MappingIntent(BaseModel):
    """Optional mapping guidance without result values.

    :param goal: Optional mapping purpose without record values., defaults to None
    :type goal: str, optional
    """

    goal: Optional[str] = Field(
        default=None, description="Optional mapping purpose without record values."
    )
