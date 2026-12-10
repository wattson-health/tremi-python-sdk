from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .strategy_analysis_change import StrategyAnalysisChange
from .strategy_analysis_addition import StrategyAnalysisAddition
from .strategy_merged_analysis_addition import StrategyMergedAnalysisAddition


class PatchedStrategyAnalysisCorrection(BaseModel):
    """Atomically save additions and corrections against viewed revision tokens.

    :param analysis_revision: Revision of the visible analysis. Send the current revision with a correction to avoid overwriting later changes., defaults to None
    :type analysis_revision: int, optional
    :param acknowledgment_revision: Revision of the run's review acknowledgment. Send the value from the current analysis to protect against stale edits and actions., defaults to None
    :type acknowledgment_revision: int, optional
    :param changes: Existing captured or computed values to update in this correction., defaults to None
    :type changes: List[StrategyAnalysisChange], optional
    :param additions: New analysis fields to save together with this correction., defaults to None
    :type additions: List[StrategyAnalysisAddition], optional
    :param merged_changes: Corrections applied to existing fields in the merged result., defaults to None
    :type merged_changes: List[StrategyAnalysisChange], optional
    :param merged_additions: New fields to add to the merged workflow results., defaults to None
    :type merged_additions: List[StrategyMergedAnalysisAddition], optional
    :param computed_changes: Corrections to values produced by the run's configured calculations., defaults to None
    :type computed_changes: List[StrategyAnalysisChange], optional
    """

    analysis_revision: Optional[int] = Field(
        default=None,
        description="Revision of the visible analysis. Send the current revision with a correction to avoid overwriting later changes.",
    )
    acknowledgment_revision: Optional[int] = Field(
        default=None,
        description="Revision of the run's review acknowledgment. Send the value from the current analysis to protect against stale edits and actions.",
    )
    changes: Optional[List[StrategyAnalysisChange]] = Field(
        default=None,
        description="Existing captured or computed values to update in this correction.",
    )
    additions: Optional[List[StrategyAnalysisAddition]] = Field(
        default=None,
        description="New analysis fields to save together with this correction.",
    )
    merged_changes: Optional[List[StrategyAnalysisChange]] = Field(
        default=None,
        description="Corrections applied to existing fields in the merged result.",
    )
    merged_additions: Optional[List[StrategyMergedAnalysisAddition]] = Field(
        default=None, description="New fields to add to the merged workflow results."
    )
    computed_changes: Optional[List[StrategyAnalysisChange]] = Field(
        default=None,
        description="Corrections to values produced by the run's configured calculations.",
    )
