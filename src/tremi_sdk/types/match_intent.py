from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class MatchIntent(BaseModel):
    """User guidance for resolving unclear source labels.

    :param goal: Optional guidance for resolving ambiguous input sources., defaults to None
    :type goal: str, optional
    """

    goal: Optional[str] = Field(
        default=None,
        description="Optional guidance for resolving ambiguous input sources.",
    )
