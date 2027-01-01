from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .channel690enum import Channel690Enum
from .finding import Finding
from .new_input import NewInput


class ConversationStep(BaseModel):
    """Editable instructions and finding definitions for a call or AI chat.

    :param channel: channel
    :type channel: Channel690Enum
    :param instructions: Reviewable conversation instructions.
    :type instructions: str
    :param findings: Proposed finding definitions and optional associations.
    :type findings: List[Finding]
    :param inputs: Additional approved placeholders.
    :type inputs: List[NewInput]
    """

    channel: Channel690Enum
    instructions: str = Field(description="Reviewable conversation instructions.")
    findings: List[Finding] = Field(
        description="Proposed finding definitions and optional associations."
    )
    inputs: List[NewInput] = Field(description="Additional approved placeholders.")
