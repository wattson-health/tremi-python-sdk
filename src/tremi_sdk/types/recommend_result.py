from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .ranked_automation import RankedAutomation


class RecommendResult(BaseModel):
    """Stable catalog order and an optional strong page-specific recommendation.

    :param ranked: Eligible automations in recommendation order.
    :type ranked: List[RankedAutomation]
    :param recommended_id: Top automation when the active page supports a strong match. Null otherwise.
    :type recommended_id: str
    """

    ranked: List[RankedAutomation] = Field(
        description="Eligible automations in recommendation order."
    )
    recommended_id: Optional[str] = Field(
        description="Top automation when the active page supports a strong match. Null otherwise."
    )
