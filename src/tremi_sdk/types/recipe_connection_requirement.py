from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .strategy_connection_provider_enum import StrategyConnectionProviderEnum


class RecipeConnectionRequirement(BaseModel):
    """An active provider authorization required to discover a recipe.

    :param provider: Provider accounts that can be authorized for Strategy execution.
    :type provider: StrategyConnectionProviderEnum
    :param external_app_key: Identifier of the provider app or integration associated with the connection., defaults to None
    :type external_app_key: str, optional
    """

    provider: StrategyConnectionProviderEnum = Field(
        description="Provider accounts that can be authorized for Strategy execution."
    )
    external_app_key: Optional[str] = Field(
        default=None,
        description="Identifier of the provider app or integration associated with the connection.",
    )
