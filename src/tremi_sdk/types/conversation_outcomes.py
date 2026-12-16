from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class ConversationOutcomes(BaseModel):
    """Per-attempt outcomes computed by the same rules as automation execution.

    :param call_answered: Whether Tremi classified this terminal call as answered. Voicemail can also be true. This result does not establish human participation., defaults to None
    :type call_answered: bool, optional
    :param reached_voicemail: The terminal call had a voicemail disconnection or explicit provider voicemail observation., defaults to None
    :type reached_voicemail: bool, optional
    :param chat_ended: The chat reached a terminal event and status. Human participation is a separate outcome., defaults to None
    :type chat_ended: bool, optional
    :param user_responded: Explicit human-response flag from a terminal chat. Null if missing, malformed or not yet terminal., defaults to None
    :type user_responded: bool, optional
    """

    call_answered: Optional[bool] = Field(
        default=None,
        description="Whether Tremi classified this terminal call as answered. Voicemail can also be true. This result does not establish human participation.",
    )
    reached_voicemail: Optional[bool] = Field(
        default=None,
        description="The terminal call had a voicemail disconnection or explicit provider voicemail observation.",
    )
    chat_ended: Optional[bool] = Field(
        default=None,
        description="The chat reached a terminal event and status. Human participation is a separate outcome.",
    )
    user_responded: Optional[bool] = Field(
        default=None,
        description="Explicit human-response flag from a terminal chat. Null if missing, malformed or not yet terminal.",
    )
