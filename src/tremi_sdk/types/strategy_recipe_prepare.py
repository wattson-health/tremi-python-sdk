from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel
from .recipe_setup_choices import RecipeSetupChoices


class StrategyRecipePrepare(BaseModel):
    """Pin the selected publication and map its slots to local resources.

    :param version: Version number of the selected configuration, component, or recipe.
    :type version: int
    :param bindings: Map from slot names or local aliases to the chosen resource IDs or value sources., defaults to None
    :type bindings: Dict[str, str], optional
    :param setup: Optional setup answers accepted by recipe preparation and explicit copy., defaults to None
    :type setup: RecipeSetupChoices, optional
    """

    version: int = Field(
        description="Version number of the selected configuration, component, or recipe."
    )
    bindings: Optional[Dict[str, str]] = Field(
        default=None,
        description="Map from slot names or local aliases to the chosen resource IDs or value sources.",
    )
    setup: Optional[RecipeSetupChoices] = Field(
        default=None,
        description="Optional setup answers accepted by recipe preparation and explicit copy.",
    )
