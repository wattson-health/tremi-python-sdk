from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .strategy_recipe import StrategyRecipe


class StrategyRecipeList(BaseModel):
    """Eligible recipes; counts never include hidden catalog entries.

    :param count: Total number of records matching the current query before pagination., defaults to None
    :type count: int, optional
    :param results: Entries returned on this page or in the current discovery result., defaults to None
    :type results: List[StrategyRecipe], optional
    """

    count: Optional[int] = Field(
        default=None,
        description="Total number of records matching the current query before pagination.",
    )
    results: Optional[List[StrategyRecipe]] = Field(
        default=None,
        description="Entries returned on this page or in the current discovery result.",
    )
