from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class StrategyRunAcknowledgmentState(BaseModel):
    """Safe release eligibility and confirmation required for retrying failed effects.

    :param can_acknowledge: Whether the current review revision can be acknowledged.
    :type can_acknowledge: bool
    :param has_action_failures: Whether one or more follow-up actions failed.
    :type has_action_failures: bool
    :param requires_duplicate_confirmation: Whether the operation requires confirming a possible repeat of an external effect.
    :type requires_duplicate_confirmation: bool
    """

    can_acknowledge: bool = Field(
        description="Whether the current review revision can be acknowledged."
    )
    has_action_failures: bool = Field(
        description="Whether one or more follow-up actions failed."
    )
    requires_duplicate_confirmation: bool = Field(
        description="Whether the operation requires confirming a possible repeat of an external effect."
    )
