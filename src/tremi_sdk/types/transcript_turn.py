from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .role_enum import RoleEnum


class TranscriptTurn(BaseModel):
    """One turn of dialogue. Historical free text may lack a speaker and timing.

    :param role: Speaker recorded for this turn. Null for dialogue recovered from historical plain text. * `agent` - agent * `user` - user
    :type role: RoleEnum
    :param content: Permitted text captured in this turn of dialogue.
    :type content: str
    :param start: Call start offset in seconds from the mixed recording. Zero also serves as the playback fallback when timing is missing., defaults to None
    :type start: float, optional
    :param end: Call end offset in seconds from the mixed recording. Defaults to zero when timing is missing., defaults to None
    :type end: float, optional
    :param created_at: Absolute creation time of the first chat message in this turn. Omitted when unknown., defaults to None
    :type created_at: str, optional
    """

    role: Optional[RoleEnum] = Field(
        description="Speaker recorded for this turn. Null for dialogue recovered from historical plain text. * `agent` - agent * `user` - user"
    )
    content: str = Field(
        description="Permitted text captured in this turn of dialogue."
    )
    start: Optional[float] = Field(
        default=None,
        description="Call start offset in seconds from the mixed recording. Zero also serves as the playback fallback when timing is missing.",
    )
    end: Optional[float] = Field(
        default=None,
        description="Call end offset in seconds from the mixed recording. Defaults to zero when timing is missing.",
    )
    created_at: Optional[str] = Field(
        default=None,
        description="Absolute creation time of the first chat message in this turn. Omitted when unknown.",
    )
