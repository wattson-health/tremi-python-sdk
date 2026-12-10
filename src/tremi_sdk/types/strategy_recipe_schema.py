from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel
from .format_version_enum import FormatVersionEnum
from .recipe_slot import RecipeSlot
from .audience_enum import AudienceEnum
from .recipe_connection_requirement import RecipeConnectionRequirement
from .recipe_input_field import RecipeInputField


class StrategyRecipeSchema(BaseModel):
    """A portable document; local audience IDs and publication state are excluded.

    :param format_version: format_version, defaults to None
    :type format_version: FormatVersionEnum, optional
    :param recipe_id: UUID of the recipe used to prepare or create this automation.
    :type recipe_id: str
    :param key: Stable machine-readable key referenced by related configuration or lookups.
    :type key: str
    :param name: Display name used to identify the selected resource to a person.
    :type name: str
    :param description: Human-readable explanation displayed with this resource in the catalog or dashboard., defaults to None
    :type description: str, optional
    :param category: Provider catalog category used to classify or filter apps., defaults to None
    :type category: str, optional
    :param config: Automation definition describing inputs, communications, completion behavior and actions.
    :type config: Dict[str, Any]
    :param tags: Labels associated with the selected app, recipe, or agent release., defaults to None
    :type tags: List[str], optional
    :param slots: Named resource choices required to prepare this recipe in an organization., defaults to None
    :type slots: List[RecipeSlot], optional
    :param audience: audience, defaults to None
    :type audience: AudienceEnum, optional
    :param required_connections: Provider accounts that must be connected before the recipe can be used., defaults to None
    :type required_connections: List[RecipeConnectionRequirement], optional
    :param input_fields: Definitions of editable input values available before saving the resource., defaults to None
    :type input_fields: List[RecipeInputField], optional
    """

    format_version: Optional[FormatVersionEnum] = Field(default=None)
    recipe_id: str = Field(
        description="UUID of the recipe used to prepare or create this automation."
    )
    key: str = Field(
        description="Stable machine-readable key referenced by related configuration or lookups."
    )
    name: str = Field(
        description="Display name used to identify the selected resource to a person."
    )
    description: Optional[str] = Field(
        default=None,
        description="Human-readable explanation displayed with this resource in the catalog or dashboard.",
    )
    category: Optional[str] = Field(
        default=None,
        description="Provider catalog category used to classify or filter apps.",
    )
    config: Dict[str, Any] = Field(
        description="Automation definition describing inputs, communications, completion behavior and actions."
    )
    tags: Optional[List[str]] = Field(
        default=None,
        description="Labels associated with the selected app, recipe, or agent release.",
    )
    slots: Optional[List[RecipeSlot]] = Field(
        default=None,
        description="Named resource choices required to prepare this recipe in an organization.",
    )
    audience: Optional[AudienceEnum] = Field(default=None)
    required_connections: Optional[List[RecipeConnectionRequirement]] = Field(
        default=None,
        description="Provider accounts that must be connected before the recipe can be used.",
    )
    input_fields: Optional[List[RecipeInputField]] = Field(
        default=None,
        description="Definitions of editable input values available before saving the resource.",
    )
