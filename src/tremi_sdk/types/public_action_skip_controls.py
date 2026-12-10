from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class PublicActionSkipControls(BaseModel):
    """Describe skip eligibility and the required optimistic token.

    :param can_skip: Whether this particular action is eligible to be skipped with the displayed evidence.
    :type can_skip: bool
    :param unavailable_reason: Reason options or captured values could not be loaded.
    :type unavailable_reason: str
    :param action_version: Version of the execution evidence reviewed by the caller. Use it to guard action changes.
    :type action_version: str
    """

    can_skip: bool = Field(
        description="Whether this particular action is eligible to be skipped with the displayed evidence."
    )
    unavailable_reason: str = Field(
        description="Reason options or captured values could not be loaded."
    )
    action_version: str = Field(
        description="Version of the execution evidence reviewed by the caller. Use it to guard action changes."
    )
