from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .strategy_draft_config_schema import StrategyDraftConfigSchema
from .strategy_draft_setup_schema import StrategyDraftSetupSchema


class WorkingDraft(BaseModel):
    """Complete native authoring state, including input defaults and pending setup.

    :param name: Current automation name.
    :type name: str
    :param description: Current automation description.
    :type description: str
    :param config: A complete authoring definition with explicit pending resource references.
    :type config: StrategyDraftConfigSchema
    :param draft_setup: Pending resource choices. Null means no pending setup., defaults to None
    :type draft_setup: StrategyDraftSetupSchema, optional
    """

    name: str = Field(description="Current automation name.")
    description: str = Field(description="Current automation description.")
    config: StrategyDraftConfigSchema = Field(
        description="A complete authoring definition with explicit pending resource references."
    )
    draft_setup: Optional[StrategyDraftSetupSchema] = Field(
        default=None,
        description="Pending resource choices. Null means no pending setup.",
    )
