from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .strategy_capability_app_projection import StrategyCapabilityAppProjection


class StrategyCapabilityAppListProjection(BaseModel):
    """StrategyCapabilityAppListProjection

    :param count: Total number of records matching the current query before pagination.
    :type count: int
    :param total_count: Total number of provider entries that match the current selection, when available., defaults to None
    :type total_count: int, optional
    :param next_cursor: Opaque cursor to send with the next provider discovery request., defaults to None
    :type next_cursor: str, optional
    :param results: Entries returned on this page or in the current discovery result.
    :type results: List[StrategyCapabilityAppProjection]
    """

    count: int = Field(
        description="Total number of records matching the current query before pagination."
    )
    total_count: Optional[int] = Field(
        default=None,
        description="Total number of provider entries that match the current selection, when available.",
    )
    next_cursor: Optional[str] = Field(
        default=None,
        description="Opaque cursor to send with the next provider discovery request.",
    )
    results: List[StrategyCapabilityAppProjection] = Field(
        description="Entries returned on this page or in the current discovery result."
    )
