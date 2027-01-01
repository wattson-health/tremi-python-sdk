from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .unresolved_slot_state_enum import UnresolvedSlotStateEnum


class UnresolvedSlot(BaseModel):
    """An input slot that must not be changed by the host.

    :param key: Input key from the requested row.
    :type key: str
    :param state: state
    :type state: UnresolvedSlotStateEnum
    """

    key: str = Field(description="Input key from the requested row.")
    state: UnresolvedSlotStateEnum
