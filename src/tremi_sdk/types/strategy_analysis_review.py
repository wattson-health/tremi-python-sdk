from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .strategy_analysis_result import StrategyAnalysisResult
from .strategy_merged_analysis_result import StrategyMergedAnalysisResult
from .strategy_computed_result import StrategyComputedResult


class StrategyAnalysisReview(BaseModel):
    """Revision token and edit eligibility accompany the displayed observations.

    :param analysis_revision: Revision of the visible analysis. Send the current revision with a correction to avoid overwriting later changes.
    :type analysis_revision: int
    :param acknowledgment_revision: Revision of the run's review acknowledgment. Send the value from the current analysis to protect against stale edits and actions.
    :type acknowledgment_revision: int
    :param can_edit: Whether this caller can make a correction at the displayed revision.
    :type can_edit: bool
    :param merge_preserve_nonempty: Whether merging keeps an earlier nonempty value when a later observation is empty., defaults to None
    :type merge_preserve_nonempty: bool, optional
    :param results: Conversation-specific observations, including the current corrected value of each field.
    :type results: List[StrategyAnalysisResult]
    :param merged: Result combining eligible conversation observations for the current run., defaults to None
    :type merged: StrategyMergedAnalysisResult, optional
    :param computed: Current values calculated from accepted inputs or captured analysis., defaults to None
    :type computed: StrategyComputedResult, optional
    """

    analysis_revision: int = Field(
        description="Revision of the visible analysis. Send the current revision with a correction to avoid overwriting later changes."
    )
    acknowledgment_revision: int = Field(
        description="Revision of the run's review acknowledgment. Send the value from the current analysis to protect against stale edits and actions."
    )
    can_edit: bool = Field(
        description="Whether this caller can make a correction at the displayed revision."
    )
    merge_preserve_nonempty: Optional[bool] = Field(
        default=None,
        description="Whether merging keeps an earlier nonempty value when a later observation is empty.",
    )
    results: List[StrategyAnalysisResult] = Field(
        description="Conversation-specific observations, including the current corrected value of each field."
    )
    merged: Optional[StrategyMergedAnalysisResult] = Field(
        default=None,
        description="Result combining eligible conversation observations for the current run.",
    )
    computed: Optional[StrategyComputedResult] = Field(
        default=None,
        description="Current values calculated from accepted inputs or captured analysis.",
    )
