from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AttemptRestriction(BaseModel):
    """Selected attempt within its run, kept distinct from run-level scope.

    :param run_id: Owning run identity.
    :type run_id: str
    :param attempt_id: Exact conversation attempt identity.
    :type attempt_id: str
    """

    run_id: str = Field(description="Owning run identity.")
    attempt_id: str = Field(description="Exact conversation attempt identity.")
