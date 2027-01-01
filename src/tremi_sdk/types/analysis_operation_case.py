from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .trigger_enum import TriggerEnum
from .analysis_automation import AnalysisAutomation
from .author_intent import AuthorIntent
from .analysis_interactions import AnalysisInteractions


class AnalysisOperationCase(BaseModel):
    """Investigate only authorized run evidence for one explicit question.

    :param trigger: * `automatic` - automatic * `explicit` - explicit
    :type trigger: TriggerEnum
    :param automation_context: Authorize evidence belonging to this exact automation.
    :type automation_context: AnalysisAutomation
    :param user_intent: Requested new workflow or authorized edit.
    :type user_intent: AuthorIntent
    :param interaction_context: Limit selected evidence before any reading or provider dispatch., defaults to None
    :type interaction_context: AnalysisInteractions, optional
    """

    trigger: TriggerEnum = Field(
        description="* `automatic` - automatic * `explicit` - explicit"
    )
    automation_context: AnalysisAutomation = Field(
        description="Authorize evidence belonging to this exact automation."
    )
    user_intent: AuthorIntent = Field(
        description="Requested new workflow or authorized edit."
    )
    interaction_context: Optional[AnalysisInteractions] = Field(
        default=None,
        description="Limit selected evidence before any reading or provider dispatch.",
    )
