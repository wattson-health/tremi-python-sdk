from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .public_run_group import PublicRunGroup


class PublicRunGroupAction(BaseModel):
    """Summarize the group and report how many runs the operation affected.

    :param group: Summarize a group and available operations without exposing member identity data.
    :type group: PublicRunGroup
    :param changed_count: Number of affected runs that changed state because of the group command., defaults to None
    :type changed_count: int, optional
    :param unchanged_count: Number of group members that kept their previous state after the requested operation., defaults to None
    :type unchanged_count: int, optional
    """

    group: PublicRunGroup = Field(
        description="Summarize a group and available operations without exposing member identity data."
    )
    changed_count: Optional[int] = Field(
        default=None,
        description="Number of affected runs that changed state because of the group command.",
    )
    unchanged_count: Optional[int] = Field(
        default=None,
        description="Number of group members that kept their previous state after the requested operation.",
    )
