from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .strategy_merged_analysis_parameter import StrategyMergedAnalysisParameter


class StrategyMergedAnalysisResult(BaseModel):
    """The saved workflow projection and whether conversation sources have changed.

    :param id: UUID of the result combining observations from the run's eligible conversations.
    :type id: str
    :param merged_at: Time the current merged result was saved.
    :type merged_at: str
    :param outdated: Whether the result was calculated from an earlier source revision.
    :type outdated: bool
    :param parameters: Named values captured, merged or computed for this result.
    :type parameters: List[StrategyMergedAnalysisParameter]
    """

    id: str = Field(
        description="UUID of the result combining observations from the run's eligible conversations."
    )
    merged_at: str = Field(description="Time the current merged result was saved.")
    outdated: bool = Field(
        description="Whether the result was calculated from an earlier source revision."
    )
    parameters: List[StrategyMergedAnalysisParameter] = Field(
        description="Named values captured, merged or computed for this result."
    )
