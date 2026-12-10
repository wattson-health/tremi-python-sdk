from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .mode_fa9enum import ModeFa9Enum


class RecipePropertyPolicy(BaseModel):
    """A reviewed portable default or a value supplied by the organization. Ask fields cannot hold example values, keeping reference-account selections out of published templates and repository exports.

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
