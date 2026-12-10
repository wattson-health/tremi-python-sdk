from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class StrategyPromptFieldsSchema(BaseModel):
    """Instructions for an explicitly selected managed agent. Absence retains legacy dispatch behavior. An explicit object, including empty strings, opts an edited step into the opening/focus/closing contract.

    :param opening: Opening line or instruction used when the conversation begins., defaults to None
    :type opening: str, optional
    :param focus_points: Key instructions or topics the agent should address in the conversation., defaults to None
    :type focus_points: str, optional
    :param closing: Instructions or message to use at the end of the outgoing conversation., defaults to None
    :type closing: str, optional
    """

    opening: Optional[str] = Field(
        default=None,
        description="Opening line or instruction used when the conversation begins.",
    )
    focus_points: Optional[str] = Field(
        default=None,
        description="Key instructions or topics the agent should address in the conversation.",
    )
    closing: Optional[str] = Field(
        default=None,
        description="Instructions or message to use at the end of the outgoing conversation.",
    )
