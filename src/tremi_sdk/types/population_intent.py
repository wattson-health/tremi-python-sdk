from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .population_action_enum import PopulationActionEnum


class PopulationIntent(BaseModel):
    """Distinguish a deliberate fill from a reviewed suggestion.

    :param population_action: * `fill` - fill * `suggest` - suggest, defaults to None
    :type population_action: PopulationActionEnum, optional
    :param reuse_confirmed: Use authorized confirmed relationships, defaulting to true., defaults to None
    :type reuse_confirmed: bool, optional
    """

    population_action: Optional[PopulationActionEnum] = Field(
        default=None, description="* `fill` - fill * `suggest` - suggest"
    )
    reuse_confirmed: Optional[bool] = Field(
        default=None,
        description="Use authorized confirmed relationships, defaulting to true.",
    )
