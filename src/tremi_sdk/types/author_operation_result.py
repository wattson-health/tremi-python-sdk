from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .working_draft import WorkingDraft
from .review_association import ReviewAssociation
from .strategy_validation_warning import StrategyValidationWarning


class AuthorOperationResult(BaseModel):
    """Normalized native draft ready for explicit review.

    :param draft: Complete native authoring state, including input defaults and pending setup.
    :type draft: WorkingDraft
    :param bindings: Page-qualified source and destination bindings in selection order.
    :type bindings: List[ReviewAssociation]
    :param warnings: Structured validation warnings in review order.
    :type warnings: List[StrategyValidationWarning]
    :param advisories: Additional reviewing guidance.
    :type advisories: List[str]
    """

    draft: WorkingDraft = Field(
        description="Complete native authoring state, including input defaults and pending setup."
    )
    bindings: List[ReviewAssociation] = Field(
        description="Page-qualified source and destination bindings in selection order."
    )
    warnings: List[StrategyValidationWarning] = Field(
        description="Structured validation warnings in review order."
    )
    advisories: List[str] = Field(description="Additional reviewing guidance.")
