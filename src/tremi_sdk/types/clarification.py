from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class Clarification(BaseModel):
    """A prior question and the answer the user supplied.

    :param question: Question returned by the previous operation.
    :type question: str
    :param answer: User's answer to this question.
    :type answer: str
    """

    question: str = Field(description="Question returned by the previous operation.")
    answer: str = Field(description="User's answer to this question.")
