from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class AnalysisCorrectionHistory(BaseModel):
    """Who added, corrected or restored a value and the value used at that time.

    :param changed_at: Time the review entry recorded this change.
    :type changed_at: str
    :param edited_by: Recorded identity of the person who saved the change, when available.
    :type edited_by: str
    :param restored_original: Whether this history entry removed a correction and restored the original value.
    :type restored_original: bool
    :param value: Value supplied for this field, interpreted according to its declared type.
    :type value: Any
    :param event: Provider event or automation trigger information used to start or match this run., defaults to None
    :type event: str, optional
    """

    changed_at: str = Field(description="Time the review entry recorded this change.")
    edited_by: Optional[str] = Field(
        description="Recorded identity of the person who saved the change, when available."
    )
    restored_original: bool = Field(
        description="Whether this history entry removed a correction and restored the original value."
    )
    value: Optional[Any] = Field(
        description="Value supplied for this field, interpreted according to its declared type."
    )
    event: Optional[str] = Field(
        default=None,
        description="Provider event or automation trigger information used to start or match this run.",
    )
