from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .status082enum import Status082Enum
from .strategy_draft_config_schema import StrategyDraftConfigSchema
from .strategy_draft_setup_schema import StrategyDraftSetupSchema
from .recipe_source import RecipeSource


class PublicAutomationCreate(BaseModel):
    """Create a scoped draft using the same canonical configuration as the builder.

    :param id: Stable UUID for this Strategy resource., defaults to None
    :type id: str, optional
    :param name: Organization-visible name for this Strategy blueprint.
    :type name: str
    :param description: Optional explanation of the objective and intended use., defaults to None
    :type description: str, optional
    :param status: * `draft` - Draft * `activating` - Activating * `enabled` - Enabled * `activation_failed` - Activation failed * `archived` - Archived
    :type status: Status082Enum
    :param version: Monotonic executable-config version managed by StrategyManager., defaults to None
    :type version: int, optional
    :param config: A complete authoring definition with explicit pending resource references.
    :type config: StrategyDraftConfigSchema
    :param draft_setup: Setup resources and bindings that still need to be reviewed for this draft., defaults to None
    :type draft_setup: StrategyDraftSetupSchema, optional
    :param recipe_source: Identify an already prepared recipe when saving a local edited workflow., defaults to None
    :type recipe_source: RecipeSource, optional
    :param creation_key: Caller-generated UUID used to retry creation of the same draft without creating duplicates., defaults to None
    :type creation_key: str, optional
    """

    id: Optional[str] = Field(
        default=None, description="Stable UUID for this Strategy resource."
    )
    name: str = Field(
        description="Organization-visible name for this Strategy blueprint."
    )
    description: Optional[str] = Field(
        default=None,
        description="Optional explanation of the objective and intended use.",
    )
    status: Status082Enum = Field(
        description="* `draft` - Draft * `activating` - Activating * `enabled` - Enabled * `activation_failed` - Activation failed * `archived` - Archived"
    )
    version: Optional[int] = Field(
        default=None,
        description="Monotonic executable-config version managed by StrategyManager.",
    )
    config: StrategyDraftConfigSchema = Field(
        description="A complete authoring definition with explicit pending resource references."
    )
    draft_setup: Optional[StrategyDraftSetupSchema] = Field(
        default=None,
        description="Setup resources and bindings that still need to be reviewed for this draft.",
    )
    recipe_source: Optional[RecipeSource] = Field(
        default=None,
        description="Identify an already prepared recipe when saving a local edited workflow.",
    )
    creation_key: Optional[str] = Field(
        default=None,
        description="Caller-generated UUID used to retry creation of the same draft without creating duplicates.",
    )
