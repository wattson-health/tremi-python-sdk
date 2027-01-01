from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .kind3f9enum import Kind3f9Enum
from .edit_c69enum import EditC69Enum


class ActionIntent(BaseModel):
    """Goal and action kind for the requested edit.

    :param goal: User's desired outcome for this operation.
    :type goal: str
    :param action_kind: action_kind
    :type action_kind: Kind3f9Enum
    :param edit: * `add` - add * `refine` - refine * `replace` - replace, defaults to None
    :type edit: EditC69Enum, optional
    """

    goal: str = Field(description="User's desired outcome for this operation.")
    action_kind: Kind3f9Enum
    edit: Optional[EditC69Enum] = Field(
        default=None,
        description="* `add` - add * `refine` - refine * `replace` - replace",
    )
