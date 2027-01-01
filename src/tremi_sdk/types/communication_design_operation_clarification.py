from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .ai_clarification_kind_enum import AiClarificationKindEnum


class CommunicationDesignOperationClarification(BaseModel):
    """CommunicationDesignOperationClarification

    :param request_id: Request identity supplied by the caller.
    :type request_id: str
    :param status: * `clarification` - clarification
    :type status: AiClarificationKindEnum
    :param question: Answer this question in a fresh request with the earlier decisions.
    :type question: str
    """

    request_id: str = Field(description="Request identity supplied by the caller.")
    status: AiClarificationKindEnum = Field(
        default="clarification", description="* `clarification` - clarification"
    )
    question: str = Field(
        description="Answer this question in a fresh request with the earlier decisions."
    )
