from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel


class RecipeSlotOptionsRequest(BaseModel):
    """Read compatible choices after selecting any required connection slots.

    :param version: Version number of the selected configuration, component, or recipe.
    :type version: int
    :param slot: Definition of the configurable input, connection or resource choice.
    :type slot: str
    :param bindings: Map from slot names or local aliases to the chosen resource IDs or value sources., defaults to None
    :type bindings: Dict[str, str], optional
    """

    version: int = Field(
        description="Version number of the selected configuration, component, or recipe."
    )
    slot: str = Field(
        description="Definition of the configurable input, connection or resource choice."
    )
    bindings: Optional[Dict[str, str]] = Field(
        default=None,
        description="Map from slot names or local aliases to the chosen resource IDs or value sources.",
    )
