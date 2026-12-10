from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class RecipeSource(BaseModel):
    """Identify an already prepared recipe when saving a local edited workflow.

    :param recipe_id: UUID of the recipe used to prepare or create this automation.
    :type recipe_id: str
    :param version: Version number of the selected configuration, component, or recipe.
    :type version: int
    """

    recipe_id: str = Field(
        description="UUID of the recipe used to prepare or create this automation."
    )
    version: int = Field(
        description="Version number of the selected configuration, component, or recipe."
    )
