from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .transcript_turn import TranscriptTurn


class TranscriptContent(BaseModel):
    """Dialogue and optional recording for one call or chat attempt.

    :param transcript: Ordered dialogue from one permitted source. Null when only a recording is available.
    :type transcript: List[TranscriptTurn]
    :param recording_url: Stored mixed recording URL for this call, returned only on request. Null when unavailable or restricted. Use directly without passing the Tremi API key., defaults to None
    :type recording_url: str, optional
    """

    transcript: Optional[List[TranscriptTurn]] = Field(
        description="Ordered dialogue from one permitted source. Null when only a recording is available."
    )
    recording_url: Optional[str] = Field(
        default=None,
        description="Stored mixed recording URL for this call, returned only on request. Null when unavailable or restricted. Use directly without passing the Tremi API key.",
    )
