from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .computed_parameter_definition import ComputedParameterDefinition
from .analysis_correction_history import AnalysisCorrectionHistory


class StrategyComputedParameter(BaseModel):
    """Built values with dependency-aware masking, failures and refresh provenance.

    :param id: UUID of the computed field to use if submitting a correction.
    :type id: str
    :param key: Stable machine-readable key referenced by related configuration or lookups.
    :type key: str
    :param display_name: User-facing label for this field or resource.
    :type display_name: str
    :param definition: One JSONata expression and its reviewer-editable output contract. Keys identify outputs across action references. Output schemas constrain values without fetching external schema resources. Null is allowed unless the optional JSON Schema excludes it.
    :type definition: ComputedParameterDefinition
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
    :param error_code: Machine-readable classification of the operation's latest error, when available.
    :type error_code: str
    :param error_position: Location of the failing token or expression in the submitted calculation.
    :type error_position: int
    :param error_message: Expose actionable fixed messages, never raw evaluator exceptions., defaults to None
    :type error_message: str, optional
    :param outdated: Whether the result was calculated from an earlier source revision.
    :type outdated: bool
    """

    id: str = Field(
        description="UUID of the computed field to use if submitting a correction."
    )
    key: str = Field(
        description="Stable machine-readable key referenced by related configuration or lookups."
    )
    display_name: str = Field(
        description="User-facing label for this field or resource."
    )
    definition: ComputedParameterDefinition = Field(
        description="One JSONata expression and its reviewer-editable output contract. Keys identify outputs across action references. Output schemas constrain values without fetching external schema resources. Null is allowed unless the optional JSON Schema excludes it."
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
    error_code: str = Field(
        description="Machine-readable classification of the operation's latest error, when available."
    )
    error_position: Optional[int] = Field(
        description="Location of the failing token or expression in the submitted calculation."
    )
    error_message: Optional[str] = Field(
        default=None,
        description="Expose actionable fixed messages, never raw evaluator exceptions.",
    )
    outdated: bool = Field(
        description="Whether the result was calculated from an earlier source revision."
    )
