from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .strategy_draft_config_schema import StrategyDraftConfigSchema
from .strategy_draft_setup_schema import StrategyDraftSetupSchema
from .recipe_setup_issue import RecipeSetupIssue


class RecipePrepared(BaseModel):
    """A normal workflow config and scalar recipe provenance, without writes.

    :param recipe_id: UUID of the recipe used to prepare or create this automation.
    :type recipe_id: str
    :param key: Stable machine-readable key referenced by related configuration or lookups.
    :type key: str
    :param version: Version number of the selected configuration, component, or recipe.
    :type version: int
    :param name: Display name used to identify the selected resource to a person.
    :type name: str
    :param description: Human-readable explanation displayed with this resource in the catalog or dashboard.
    :type description: str
    :param config: A complete authoring definition with explicit pending resource references.
    :type config: StrategyDraftConfigSchema
    :param draft_setup: Setup resources and bindings that still need to be reviewed for this draft., defaults to None
    :type draft_setup: StrategyDraftSetupSchema, optional
    :param setup_issues: Preparation findings that identify missing or incompatible setup resources., defaults to None
    :type setup_issues: List[RecipeSetupIssue], optional
    """

    recipe_id: str = Field(
        description="UUID of the recipe used to prepare or create this automation."
    )
    key: str = Field(
        description="Stable machine-readable key referenced by related configuration or lookups."
    )
    version: int = Field(
        description="Version number of the selected configuration, component, or recipe."
    )
    name: str = Field(
        description="Display name used to identify the selected resource to a person."
    )
    description: str = Field(
        description="Human-readable explanation displayed with this resource in the catalog or dashboard."
    )
    config: StrategyDraftConfigSchema = Field(
        description="A complete authoring definition with explicit pending resource references."
    )
    draft_setup: Optional[StrategyDraftSetupSchema] = Field(
        default=None,
        description="Setup resources and bindings that still need to be reviewed for this draft.",
    )
    setup_issues: Optional[List[RecipeSetupIssue]] = Field(
        default=None,
        description="Preparation findings that identify missing or incompatible setup resources.",
    )
