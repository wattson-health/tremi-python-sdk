from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class IncomingAnalysisField(BaseModel):
    """Display a receiving agent's declared analysis field without its prompt.

    :param name: Field name available to incoming conversation conditions.
    :type name: str
    :param type: Declared analysis type for this field on the receiving agent.
    :type type: str
    """

    name: str = Field(
        description="Field name available to incoming conversation conditions."
    )
    type: str = Field(
        description="Declared analysis type for this field on the receiving agent."
    )
