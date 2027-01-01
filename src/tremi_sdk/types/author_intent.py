from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AuthorIntent(BaseModel):
    """Requested new workflow or authorized edit.

    :param goal: User's desired outcome for this operation.
    :type goal: str
    """

    goal: str = Field(description="User's desired outcome for this operation.")
