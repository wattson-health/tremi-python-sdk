from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class ConversationOutcomes(BaseModel):
    """Per-attempt outcomes computed by the same rules as automation execution.

    :param call_answered: Whether Tremi classified the terminal call as answered using its disconnection reason. The same call can also reach voicemail. Confirm human participation separately, for example with an explicit analysis finding., defaults to None
    :type call_answered: bool, optional
    :param reached_voicemail: Whether the terminal call had a voicemail disconnection reason or an explicit provider voicemail observation. This can be true on an answered call. A false value alone does not establish human participation., defaults to None
    :type reached_voicemail: bool, optional
    :param chat_ended: The chat reached a terminal event and status. Human participation is a separate outcome., defaults to None
    :type chat_ended: bool, optional
    :param user_responded: Explicit human-response flag from a terminal chat. Null if missing, malformed or not yet terminal., defaults to None
    :type user_responded: bool, optional
    """

    call_answered: Optional[bool] = Field(
        default=None,
        description="Whether Tremi classified the terminal call as answered using its disconnection reason. The same call can also reach voicemail. Confirm human participation separately, for example with an explicit analysis finding.",
    )
    reached_voicemail: Optional[bool] = Field(
        default=None,
        description="Whether the terminal call had a voicemail disconnection reason or an explicit provider voicemail observation. This can be true on an answered call. A false value alone does not establish human participation.",
    )
    chat_ended: Optional[bool] = Field(
        default=None,
        description="The chat reached a terminal event and status. Human participation is a separate outcome.",
    )
    user_responded: Optional[bool] = Field(
        default=None,
        description="Explicit human-response flag from a terminal chat. Null if missing, malformed or not yet terminal.",
    )
