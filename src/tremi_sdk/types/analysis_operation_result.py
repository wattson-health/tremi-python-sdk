from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .citation import Citation


class AnalysisOperationResult(BaseModel):
    """A supported answer and the selected evidence used.

    :param answer: Answer based on evidence actually inspected.
    :type answer: str
    :param citations: Nonempty ordered citations for the answer.
    :type citations: List[Citation]
    """

    answer: str = Field(description="Answer based on evidence actually inspected.")
    citations: List[Citation] = Field(
        description="Nonempty ordered citations for the answer."
    )
