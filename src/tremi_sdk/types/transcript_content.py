from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class TranscriptContent(BaseModel):
    """The captured text of a call or chat, when available.

    :param transcript: Human-readable dialogue captured for this one call or AI text conversation.
    :type transcript: str
    """

    transcript: str = Field(
        description="Human-readable dialogue captured for this one call or AI text conversation."
    )
