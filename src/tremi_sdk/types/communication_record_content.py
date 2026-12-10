from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .transcript_content import TranscriptContent
from .message_content import MessageContent
from .email_content import EmailContent

# Union type for CommunicationRecordContent
# Pydantic will attempt to validate against each type in order
CommunicationRecordContent = Union[TranscriptContent, MessageContent, EmailContent]
# TypeAdapter for runtime validation of CommunicationRecordContent
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

CommunicationRecordContent_adapter = TypeAdapter(CommunicationRecordContent)
