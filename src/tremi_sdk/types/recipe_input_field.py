from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .mode_fa9enum import ModeFa9Enum


class RecipeInputField(BaseModel):
    """A portable policy for one literal within a stable completion-action step.

    :param mode: mode, defaults to None
    :type mode: ModeFa9Enum, optional
    :param label: Human-readable name shown beside this resource or choice., defaults to None
    :type label: str, optional
    :param description: Human-readable explanation displayed with this resource in the catalog or dashboard., defaults to None
    :type description: str, optional
    :param value_type: Type expected when evaluating or storing this value., defaults to None
    :type value_type: str, optional
    :param required: Whether the user must supply this input or property to finish setup or execution., defaults to None
    :type required: bool, optional
    :param account_specific: Whether the available options depend on the selected connection., defaults to None
    :type account_specific: bool, optional
    :param value: value, defaults to None
    :type value: Any, optional
    :param key: Stable machine-readable key referenced by related configuration or lookups.
    :type key: str
    :param action_key: Key of an action in the automation's configuration.
    :type action_key: str
    :param resource_key: Stable resource slot key used in draft references and setup bindings., defaults to None
    :type resource_key: str, optional
    :param path: Path to the affected configuration field or value inside the relevant document.
    :type path: List[str]
    """

    mode: Optional[ModeFa9Enum] = Field(default=None)
    label: Optional[str] = Field(
        default=None,
        description="Human-readable name shown beside this resource or choice.",
    )
    description: Optional[str] = Field(
        default=None,
        description="Human-readable explanation displayed with this resource in the catalog or dashboard.",
    )
    value_type: Optional[str] = Field(
        default=None, description="Type expected when evaluating or storing this value."
    )
    required: Optional[bool] = Field(
        default=None,
        description="Whether the user must supply this input or property to finish setup or execution.",
    )
    account_specific: Optional[bool] = Field(
        default=None,
        description="Whether the available options depend on the selected connection.",
    )
    value: Optional[Any] = Field(default=None)
    key: str = Field(
        description="Stable machine-readable key referenced by related configuration or lookups."
    )
    action_key: str = Field(
        description="Key of an action in the automation's configuration."
    )
    resource_key: Optional[str] = Field(
        default=None,
        description="Stable resource slot key used in draft references and setup bindings.",
    )
    path: List[str] = Field(
        description="Path to the affected configuration field or value inside the relevant document."
    )
