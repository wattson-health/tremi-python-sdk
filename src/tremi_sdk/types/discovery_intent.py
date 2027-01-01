from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class DiscoveryIntent(BaseModel):
    """Optional goal for discovery beyond the selected page.

    :param goal: Optional goal. With a blank goal, use the supplied page or facts., defaults to None
    :type goal: str, optional
    """

    goal: Optional[str] = Field(
        default=None,
        description="Optional goal. With a blank goal, use the supplied page or facts.",
    )
