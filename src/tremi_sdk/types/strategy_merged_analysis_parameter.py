from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .analysis_definition import AnalysisDefinition
from .analysis_correction_history import AnalysisCorrectionHistory
from .merged_analysis_source import MergedAnalysisSource


class StrategyMergedAnalysisParameter(BaseModel):
    """Reuse typed review fields while exposing workflow ownership and refresh history.

    :param id: UUID of the merged analysis field that can be corrected at the current revision.
    :type id: str
    :param key: Stable machine-readable key referenced by related configuration or lookups.
    :type key: str
    :param display_name: User-facing label for this field or resource.
    :type display_name: str
    :param definition: Value constraints and ownership, including locally authored JSON fields.
    :type definition: AnalysisDefinition
    :param original_present: Whether the capture originally included a value for this field.
    :type original_present: bool
    :param original_value: Value captured before any manual corrections.
    :type original_value: Any
    :param has_correction: Whether someone changed this field after the original observation.
    :type has_correction: bool
    :param effective_present: Whether a current value exists after applying corrections and optional overrides.
    :type effective_present: bool
    :param effective_value: Current value after applying corrections or overrides.
    :type effective_value: Any
    :param history: Ordered corrections and audit evidence retained for this captured value., defaults to None
    :type history: List[AnalysisCorrectionHistory], optional
    :param redacted: Whether the current view hides a sensitive value., defaults to None
    :type redacted: bool, optional
    :param manual: Whether the value was explicitly entered by a reviewer.
    :type manual: bool
    :param source: Where the configured or captured value comes from., defaults to None
    :type source: MergedAnalysisSource, optional
    """

    id: str = Field(
        description="UUID of the merged analysis field that can be corrected at the current revision."
    )
    key: str = Field(
        description="Stable machine-readable key referenced by related configuration or lookups."
    )
    display_name: str = Field(
        description="User-facing label for this field or resource."
    )
    definition: AnalysisDefinition = Field(
        description="Value constraints and ownership, including locally authored JSON fields."
    )
    original_present: bool = Field(
        description="Whether the capture originally included a value for this field."
    )
    original_value: Optional[Any] = Field(
        description="Value captured before any manual corrections."
    )
    has_correction: bool = Field(
        description="Whether someone changed this field after the original observation."
    )
    effective_present: bool = Field(
        description="Whether a current value exists after applying corrections and optional overrides."
    )
    effective_value: Optional[Any] = Field(
        description="Current value after applying corrections or overrides."
    )
    history: Optional[List[AnalysisCorrectionHistory]] = Field(
        default=None,
        description="Ordered corrections and audit evidence retained for this captured value.",
    )
    redacted: Optional[bool] = Field(
        default=None, description="Whether the current view hides a sensitive value."
    )
    manual: bool = Field(
        description="Whether the value was explicitly entered by a reviewer."
    )
    source: Optional[MergedAnalysisSource] = Field(
        default=None, description="Where the configured or captured value comes from."
    )
