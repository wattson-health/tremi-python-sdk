from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AiCancellation(BaseModel):
    """Terminal or cancelled outcome for the caller's own request.

    :param outcome: Cancelled if cancellation won, otherwise the previous terminal outcome.
    :type outcome: str
    """

    outcome: str = Field(
        description="Cancelled if cancellation won, otherwise the previous terminal outcome."
    )
