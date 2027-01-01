from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .channel690enum import Channel690Enum


class FindingsIntent(BaseModel):
    """Goal for additional extraction definitions.

    :param goal: User's desired outcome for this operation.
    :type goal: str
    :param channel: channel
    :type channel: Channel690Enum
    """

    goal: str = Field(description="User's desired outcome for this operation.")
    channel: Channel690Enum
