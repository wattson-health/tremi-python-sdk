from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class StrategyCapabilityAppProjection(BaseModel):
    """StrategyCapabilityAppProjection

    :param key: Stable machine-readable key referenced by related configuration or lookups.
    :type key: str
    :param name: Display name used to identify the selected resource to a person.
    :type name: str
    :param description: Human-readable explanation displayed with this resource in the catalog or dashboard., defaults to None
    :type description: str, optional
    :param logo_url: URL of the app's or provider's logo, when available., defaults to None
    :type logo_url: str, optional
    """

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
    logo_url: Optional[str] = Field(
        default=None, description="URL of the app's or provider's logo, when available."
    )
