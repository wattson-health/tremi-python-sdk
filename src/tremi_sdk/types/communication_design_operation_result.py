from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .edit_target_shape import EditTargetShape, EditTargetShape_adapter
from .add_edit import AddEdit
from .existing_edit import ExistingEdit
from .step_shape import StepShape, StepShape_adapter
from .sms_step import SmsStep
from .email_step import EmailStep
from .conversation_step import ConversationStep
from .strategy_validation_warning import StrategyValidationWarning


class CommunicationDesignOperationResult(BaseModel):
    """One scoped communication proposal and its native warnings.

    :param target: Auditable scoped action proposal.
    :type target: EditTargetShape
    :param step: Only the editable content of the selected communication.
    :type step: StepShape
    :param warnings: Structured native review warnings.
    :type warnings: List[StrategyValidationWarning]
    """

    target: EditTargetShape = Field(description="Auditable scoped action proposal.")
    step: StepShape = Field(
        description="Only the editable content of the selected communication."
    )
    warnings: List[StrategyValidationWarning] = Field(
        description="Structured native review warnings."
    )
