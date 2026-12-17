from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class PublicActionSkipControls(BaseModel):
    """Show whether the action can be skipped and which version to review.

    :param can_skip: Whether this particular action is eligible to be skipped with the displayed evidence.
    :type can_skip: bool
    :param unavailable_reason: Why the action cannot be skipped, or blank if no reason is available.
    :type unavailable_reason: str
    :param action_version: Current action version. Copy it into observed_action_version when requesting a skip.
    :type action_version: str
    """

    can_skip: bool = Field(
        description="Whether this particular action is eligible to be skipped with the displayed evidence."
    )
    unavailable_reason: str = Field(
        description="Why the action cannot be skipped, or blank if no reason is available."
    )
    action_version: str = Field(
        description="Current action version. Copy it into observed_action_version when requesting a skip."
    )
