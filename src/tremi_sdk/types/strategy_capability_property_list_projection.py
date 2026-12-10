from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .strategy_capability_property_projection import (
    StrategyCapabilityPropertyProjection,
)


class StrategyCapabilityPropertyListProjection(BaseModel):
    """StrategyCapabilityPropertyListProjection

    :param count: Total number of records matching the current query before pagination.
    :type count: int
    :param results: Entries returned on this page or in the current discovery result.
    :type results: List[StrategyCapabilityPropertyProjection]
    """

    count: int = Field(
        description="Total number of records matching the current query before pagination."
    )
    results: List[StrategyCapabilityPropertyProjection] = Field(
        description="Entries returned on this page or in the current discovery result."
    )
