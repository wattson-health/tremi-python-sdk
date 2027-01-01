from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .edit_target_shape import EditTargetShape, EditTargetShape_adapter
from .add_edit import AddEdit
from .existing_edit import ExistingEdit
from .action_content import ActionContent
from .strategy_validation_warning import StrategyValidationWarning


class ActionDelta(BaseModel):
    """One scoped action proposal and its native warnings.

    :param target: Auditable scoped action proposal.
    :type target: EditTargetShape
    :param action: Only the approved delta to one completion action.
    :type action: ActionContent
    :param warnings: Structured native review warnings.
    :type warnings: List[StrategyValidationWarning]
    """

    target: EditTargetShape = Field(description="Auditable scoped action proposal.")
    action: ActionContent = Field(
        description="Only the approved delta to one completion action."
    )
    warnings: List[StrategyValidationWarning] = Field(
        description="Structured native review warnings."
    )
