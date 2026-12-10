from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel
from .recipe_property_policy import RecipePropertyPolicy


class RecipeCapabilityDefinition(BaseModel):
    """Credential-free instructions for creating one reusable action or event.

    :param name: Display name used to identify the selected resource to a person.
    :type name: str
    :param description: Human-readable explanation displayed with this resource in the catalog or dashboard., defaults to None
    :type description: str, optional
    :param app_key: Stable app identifier returned by the provider's app catalog.
    :type app_key: str
    :param app_name: Name of the app that supplies this action or trigger., defaults to None
    :type app_name: str, optional
    :param component_key: Provider's stable identifier for the action or trigger component.
    :type component_key: str
    :param component_name: Display name of the provider component offered to the user., defaults to None
    :type component_name: str, optional
    :param component_version: Exact version of the provider action or trigger definition.
    :type component_version: str
    :param properties: Policy for each provider property used by this portable recipe component., defaults to None
    :type properties: Dict[str, RecipePropertyPolicy], optional
    """

    name: str = Field(
        description="Display name used to identify the selected resource to a person."
    )
    description: Optional[str] = Field(
        default=None,
        description="Human-readable explanation displayed with this resource in the catalog or dashboard.",
    )
    app_key: str = Field(
        description="Stable app identifier returned by the provider's app catalog."
    )
    app_name: Optional[str] = Field(
        default=None,
        description="Name of the app that supplies this action or trigger.",
    )
    component_key: str = Field(
        description="Provider's stable identifier for the action or trigger component."
    )
    component_name: Optional[str] = Field(
        default=None,
        description="Display name of the provider component offered to the user.",
    )
    component_version: str = Field(
        description="Exact version of the provider action or trigger definition."
    )
    properties: Optional[Dict[str, RecipePropertyPolicy]] = Field(
        default=None,
        description="Policy for each provider property used by this portable recipe component.",
    )
