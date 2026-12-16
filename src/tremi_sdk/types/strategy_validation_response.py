from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .strategy_draft_config_schema import StrategyDraftConfigSchema
from .strategy_draft_setup_schema import StrategyDraftSetupSchema
from .strategy_validation_warning import StrategyValidationWarning


class StrategyValidationResponse(BaseModel):
    """Successful normalized Strategy-config validation response.

    :param valid: True when the normalized configuration can be saved as a draft. Review warnings to determine publication readiness., defaults to None
    :type valid: bool, optional
    :param config: A complete authoring definition with explicit pending resource references.
    :type config: StrategyDraftConfigSchema
    :param draft_setup: Setup resources and bindings that still need to be reviewed for this draft., defaults to None
    :type draft_setup: StrategyDraftSetupSchema, optional
    :param warnings: Findings that may need attention before publication. Existing blockers have blocks_publication set to true. Warnings do not prevent saving., defaults to None
    :type warnings: List[StrategyValidationWarning], optional
    """

    valid: Optional[bool] = Field(
        default=None,
        description="True when the normalized configuration can be saved as a draft. Review warnings to determine publication readiness.",
    )
    config: StrategyDraftConfigSchema = Field(
        description="A complete authoring definition with explicit pending resource references."
    )
    draft_setup: Optional[StrategyDraftSetupSchema] = Field(
        default=None,
        description="Setup resources and bindings that still need to be reviewed for this draft.",
    )
    warnings: Optional[List[StrategyValidationWarning]] = Field(
        default=None,
        description="Findings that may need attention before publication. Existing blockers have blocks_publication set to true. Warnings do not prevent saving.",
    )
