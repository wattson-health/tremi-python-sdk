from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ActionsRerunCreateRequest(BaseModel):
    """An empty object requests a deliberate replay."""

    pass
