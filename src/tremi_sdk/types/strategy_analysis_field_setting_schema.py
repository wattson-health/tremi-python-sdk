from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class StrategyAnalysisFieldSettingSchema(BaseModel):
    """Presentation-only field label; never part of a Retell request.

    :param display_name: User-facing label for this field or resource., defaults to None
    :type display_name: str, optional
    """

    display_name: Optional[str] = Field(
        default=None, description="User-facing label for this field or resource."
    )
