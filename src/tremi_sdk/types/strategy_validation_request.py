from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .strategy_draft_config_schema import StrategyDraftConfigSchema
from .strategy_draft_setup_schema import StrategyDraftSetupSchema


class StrategyValidationRequest(BaseModel):
    """Validate and normalize a Strategy config without persistence.

    :param config: A complete authoring definition with explicit pending resource references.
    :type config: StrategyDraftConfigSchema
    :param draft_setup: Setup resources and bindings that still need to be reviewed for this draft., defaults to None
    :type draft_setup: StrategyDraftSetupSchema, optional
    """

    config: StrategyDraftConfigSchema = Field(
        description="A complete authoring definition with explicit pending resource references."
    )
    draft_setup: Optional[StrategyDraftSetupSchema] = Field(
        default=None,
        description="Setup resources and bindings that still need to be reviewed for this draft.",
    )
