from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel
from .recipe_setup_choices import RecipeSetupChoices


class StrategyRecipeCopy(BaseModel):
    """Explicitly persist an independent draft from a prepared recipe.

    :param version: Version number of the selected configuration, component, or recipe.
    :type version: int
    :param bindings: Map from slot names or local aliases to the chosen resource IDs or value sources., defaults to None
    :type bindings: Dict[str, str], optional
    :param setup: Optional setup answers accepted by recipe preparation and explicit copy., defaults to None
    :type setup: RecipeSetupChoices, optional
    :param creation_key: Caller-generated UUID used to retry creation of the same draft without creating duplicates., defaults to None
    :type creation_key: str, optional
    :param name: Display name used to identify the selected resource to a person., defaults to None
    :type name: str, optional
    :param description: Human-readable explanation displayed with this resource in the catalog or dashboard., defaults to None
    :type description: str, optional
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
    creation_key: Optional[str] = Field(
        default=None,
        description="Caller-generated UUID used to retry creation of the same draft without creating duplicates.",
    )
    name: Optional[str] = Field(
        default=None,
        description="Display name used to identify the selected resource to a person.",
    )
    description: Optional[str] = Field(
        default=None,
        description="Human-readable explanation displayed with this resource in the catalog or dashboard.",
    )
