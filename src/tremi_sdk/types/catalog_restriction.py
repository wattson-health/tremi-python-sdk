from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class CatalogRestriction(BaseModel):
    """An ordered restriction of the real workspace catalog.

    :param automation_ids: Distinct allowed automation IDs in tie-break order. Omit for all accessible automations. An empty list offers none., defaults to None
    :type automation_ids: List[str], optional
    """

    automation_ids: Optional[List[str]] = Field(
        default=None,
        description="Distinct allowed automation IDs in tie-break order. Omit for all accessible automations. An empty list offers none.",
    )
