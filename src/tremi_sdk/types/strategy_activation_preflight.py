from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel
from .strategy_activation_dependency import StrategyActivationDependency


class StrategyActivationPreflight(BaseModel):
    """Local setup issues and dependencies to review before activation.

    :param version: Version number of the selected configuration, component, or recipe.
    :type version: int
    :param draft_revision: Current revision of the shared draft. Use this value when submitting a save or publish request., defaults to None
    :type draft_revision: int, optional
    :param issues: Setup or configuration findings with the changes needed to continue.
    :type issues: List[Dict[str, str]]
    :param dependencies: Saved resources this operation must check before it can succeed.
    :type dependencies: List[StrategyActivationDependency]
    """

    version: int = Field(
        description="Version number of the selected configuration, component, or recipe."
    )
    draft_revision: Optional[int] = Field(
        default=None,
        description="Current revision of the shared draft. Use this value when submitting a save or publish request.",
    )
    issues: List[Dict[str, str]] = Field(
        description="Setup or configuration findings with the changes needed to continue."
    )
    dependencies: List[StrategyActivationDependency] = Field(
        description="Saved resources this operation must check before it can succeed."
    )
