from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class StrategyAnalysisChange(BaseModel):
    """Set a typed value (including JSON/null), or restore the original.

    :param parameter_id: ID of the captured, computed, or merged field to change.
    :type parameter_id: str
    :param value: Value supplied for this field, interpreted according to its declared type., defaults to None
    :type value: Any, optional
    :param restore_original: Whether to remove a correction and restore the original captured value., defaults to None
    :type restore_original: bool, optional
    """

    parameter_id: str = Field(
        description="ID of the captured, computed, or merged field to change."
    )
    value: Optional[Any] = Field(
        default=None,
        description="Value supplied for this field, interpreted according to its declared type.",
    )
    restore_original: Optional[bool] = Field(
        default=None,
        description="Whether to remove a correction and restore the original captured value.",
    )
