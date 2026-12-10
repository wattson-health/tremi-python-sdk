from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .strategy_recipe_schema import StrategyRecipeSchema


class StrategyRecipe(BaseModel):
    """One published recipe with a portable identity and template document.

    :param recipe_id: UUID of the recipe used to prepare or create this automation., defaults to None
    :type recipe_id: str, optional
    :param key: Stable machine-readable key referenced by related configuration or lookups., defaults to None
    :type key: str, optional
    :param version: Version number of the selected configuration, component, or recipe., defaults to None
    :type version: int, optional
    :param name: Display name used to identify the selected resource to a person., defaults to None
    :type name: str, optional
    :param description: Human-readable explanation displayed with this resource in the catalog or dashboard., defaults to None
    :type description: str, optional
    :param category: Provider catalog category used to classify or filter apps., defaults to None
    :type category: str, optional
    :param document: A portable document; local audience IDs and publication state are excluded.
    :type document: StrategyRecipeSchema
    """

    recipe_id: Optional[str] = Field(
        default=None,
        description="UUID of the recipe used to prepare or create this automation.",
    )
    key: Optional[str] = Field(
        default=None,
        description="Stable machine-readable key referenced by related configuration or lookups.",
    )
    version: Optional[int] = Field(
        default=None,
        description="Version number of the selected configuration, component, or recipe.",
    )
    name: Optional[str] = Field(
        default=None,
        description="Display name used to identify the selected resource to a person.",
    )
    description: Optional[str] = Field(
        default=None,
        description="Human-readable explanation displayed with this resource in the catalog or dashboard.",
    )
    category: Optional[str] = Field(
        default=None,
        description="Provider catalog category used to classify or filter apps.",
    )
    document: StrategyRecipeSchema = Field(
        description="A portable document; local audience IDs and publication state are excluded."
    )
