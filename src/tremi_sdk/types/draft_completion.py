from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .strategy_completion_timeout_schema import StrategyCompletionTimeoutSchema
from .strategy_call_answered_condition_schema import StrategyCallAnsweredConditionSchema
from .strategy_reached_voicemail_condition_schema import (
    StrategyReachedVoicemailConditionSchema,
)
from .strategy_chat_ended_condition_schema import StrategyChatEndedConditionSchema
from .strategy_user_responded_condition_schema import (
    StrategyUserRespondedConditionSchema,
)
from .strategy_analysis_parameter_condition_schema import (
    StrategyAnalysisParameterConditionSchema,
)
from .draft_external_event_condition import DraftExternalEventCondition


# fernMode variant type for a shared-component member of DraftCompletionConditionsItem
class DraftCompletionConditionsItem_CallAnswered(StrategyCallAnsweredConditionSchema):
    pass


# fernMode variant type for a shared-component member of DraftCompletionConditionsItem
class DraftCompletionConditionsItem_ReachedVoicemail(
    StrategyReachedVoicemailConditionSchema
):
    pass


# fernMode variant type for a shared-component member of DraftCompletionConditionsItem
class DraftCompletionConditionsItem_ChatEnded(StrategyChatEndedConditionSchema):
    pass


# fernMode variant type for a shared-component member of DraftCompletionConditionsItem
class DraftCompletionConditionsItem_UserResponded(StrategyUserRespondedConditionSchema):
    pass


# fernMode variant type for a shared-component member of DraftCompletionConditionsItem
class DraftCompletionConditionsItem_AnalysisParameter(
    StrategyAnalysisParameterConditionSchema
):
    pass


# fernMode variant type for a shared-component member of DraftCompletionConditionsItem
class DraftCompletionConditionsItem_ExternalEvent(DraftExternalEventCondition):
    pass


# Union type for DraftCompletionConditionsItem
# Pydantic will attempt to validate against each type in order
DraftCompletionConditionsItem = Union[
    StrategyCallAnsweredConditionSchema,
    StrategyReachedVoicemailConditionSchema,
    StrategyChatEndedConditionSchema,
    StrategyUserRespondedConditionSchema,
    StrategyAnalysisParameterConditionSchema,
    DraftExternalEventCondition,
]
# TypeAdapter for runtime validation of DraftCompletionConditionsItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftCompletionConditionsItem_adapter = TypeAdapter(DraftCompletionConditionsItem)


class DraftCompletion(BaseModel):
    """Preserve completion conditions and their existing timeout rules.

    :param conditions: Any one supported condition completes the objective. With no completion conditions, completion follows the pursuit outcome. Tremi checks completion before pursuit stop. SMS replies and incoming receipts belong in pursuit stop., defaults to None
    :type conditions: List[DraftCompletionConditionsItem], optional
    :param timeout: Optional time limit for reaching the objective. Without an explicit completion rule, the pursuit outcome determines completion. Native conditions can remain unsatisfied at exhaustion. Configured external events can arrive after outreach ends., defaults to None
    :type timeout: StrategyCompletionTimeoutSchema, optional
    """

    conditions: Optional[List[DraftCompletionConditionsItem]] = Field(
        default=None,
        description="Any one supported condition completes the objective. With no completion conditions, completion follows the pursuit outcome. Tremi checks completion before pursuit stop. SMS replies and incoming receipts belong in pursuit stop.",
    )
    timeout: Optional[StrategyCompletionTimeoutSchema] = Field(
        default=None,
        description="Optional time limit for reaching the objective. Without an explicit completion rule, the pursuit outcome determines completion. Native conditions can remain unsatisfied at exhaustion. Configured external events can arrive after outreach ends.",
    )
