from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .trigger_enum import TriggerEnum
from .editor_automation import EditorAutomation
from .action_intent import ActionIntent
from .action_interactions import ActionInteractions


class ActionDesignOperationCase(BaseModel):
    """Propose an edit to one completion action within the current draft.

    :param trigger: * `automatic` - automatic * `explicit` - explicit
    :type trigger: TriggerEnum
    :param automation_context: Exact working draft, including changes that have not been saved.
    :type automation_context: EditorAutomation
    :param user_intent: Goal and action kind for the requested edit.
    :type user_intent: ActionIntent
    :param interaction_context: Exact action selection and ordered clarifications., defaults to None
    :type interaction_context: ActionInteractions, optional
    """

    trigger: TriggerEnum = Field(
        description="* `automatic` - automatic * `explicit` - explicit"
    )
    automation_context: EditorAutomation = Field(
        description="Exact working draft, including changes that have not been saved."
    )
    user_intent: ActionIntent = Field(
        description="Goal and action kind for the requested edit."
    )
    interaction_context: Optional[ActionInteractions] = Field(
        default=None, description="Exact action selection and ordered clarifications."
    )
