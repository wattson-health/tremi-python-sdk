from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .strategy_draft_config_schema import StrategyDraftConfigSchema
from .strategy_draft_setup_schema import StrategyDraftSetupSchema


class StrategyConfiguration(BaseModel):
    """Workflow settings saved independently of the live identity.

    :param config: A complete authoring definition with explicit pending resource references.
    :type config: StrategyDraftConfigSchema
    :param draft_setup: Resource selections and outstanding setup for this draft, such as the connections or capabilities to bind., defaults to None
    :type draft_setup: StrategyDraftSetupSchema, optional
    """

    config: StrategyDraftConfigSchema = Field(
        description="A complete authoring definition with explicit pending resource references."
    )
    draft_setup: Optional[StrategyDraftSetupSchema] = Field(
        default=None,
        description="Resource selections and outstanding setup for this draft, such as the connections or capabilities to bind.",
    )
