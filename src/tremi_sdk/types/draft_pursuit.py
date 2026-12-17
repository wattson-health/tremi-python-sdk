from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .strategy_business_hours_schema import StrategyBusinessHoursSchema
from .strategy_contact_hours_schema import StrategyContactHoursSchema
from .strategy_pursuit_destinations_schema import StrategyPursuitDestinationsSchema
from .draft_senders import DraftSenders
from .strategy_message_pursuit_step_schema import StrategyMessagePursuitStepSchema
from .strategy_email_pursuit_step_schema import StrategyEmailPursuitStepSchema
from .strategy_call_pursuit_step_schema import StrategyCallPursuitStepSchema
from .strategy_chat_pursuit_step_schema import StrategyChatPursuitStepSchema
from .strategy_call_answered_condition_schema import StrategyCallAnsweredConditionSchema
from .strategy_sms_reply_received_condition_schema import (
    StrategySmsReplyReceivedConditionSchema,
)
from .strategy_reached_voicemail_condition_schema import (
    StrategyReachedVoicemailConditionSchema,
)
from .strategy_chat_ended_condition_schema import StrategyChatEndedConditionSchema
from .strategy_user_responded_condition_schema import (
    StrategyUserRespondedConditionSchema,
)
from .strategy_incoming_chat_received_condition_schema import (
    StrategyIncomingChatReceivedConditionSchema,
)
from .strategy_incoming_call_received_condition_schema import (
    StrategyIncomingCallReceivedConditionSchema,
)
from .strategy_analysis_parameter_condition_schema import (
    StrategyAnalysisParameterConditionSchema,
)
from .draft_external_event_condition import DraftExternalEventCondition


# fernMode variant type for a shared-component member of DraftPursuitStepsItem
class DraftPursuitStepsItem_Message(StrategyMessagePursuitStepSchema):
    pass


# fernMode variant type for a shared-component member of DraftPursuitStepsItem
class DraftPursuitStepsItem_Email(StrategyEmailPursuitStepSchema):
    pass


# fernMode variant type for a shared-component member of DraftPursuitStepsItem
class DraftPursuitStepsItem_Call(StrategyCallPursuitStepSchema):
    pass


# fernMode variant type for a shared-component member of DraftPursuitStepsItem
class DraftPursuitStepsItem_Chat(StrategyChatPursuitStepSchema):
    pass


# Union type for DraftPursuitStepsItem
# Pydantic will attempt to validate against each type in order
DraftPursuitStepsItem = Union[
    StrategyMessagePursuitStepSchema,
    StrategyEmailPursuitStepSchema,
    StrategyCallPursuitStepSchema,
    StrategyChatPursuitStepSchema,
]
# TypeAdapter for runtime validation of DraftPursuitStepsItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftPursuitStepsItem_adapter = TypeAdapter(DraftPursuitStepsItem)


# fernMode variant type for a shared-component member of DraftPursuitStopConditionsItem
class DraftPursuitStopConditionsItem_CallAnswered(StrategyCallAnsweredConditionSchema):
    pass


# fernMode variant type for a shared-component member of DraftPursuitStopConditionsItem
class DraftPursuitStopConditionsItem_SmsReplyReceived(
    StrategySmsReplyReceivedConditionSchema
):
    pass


# fernMode variant type for a shared-component member of DraftPursuitStopConditionsItem
class DraftPursuitStopConditionsItem_ReachedVoicemail(
    StrategyReachedVoicemailConditionSchema
):
    pass


# fernMode variant type for a shared-component member of DraftPursuitStopConditionsItem
class DraftPursuitStopConditionsItem_ChatEnded(StrategyChatEndedConditionSchema):
    pass


# fernMode variant type for a shared-component member of DraftPursuitStopConditionsItem
class DraftPursuitStopConditionsItem_UserResponded(
    StrategyUserRespondedConditionSchema
):
    pass


# fernMode variant type for a shared-component member of DraftPursuitStopConditionsItem
class DraftPursuitStopConditionsItem_IncomingChatReceived(
    StrategyIncomingChatReceivedConditionSchema
):
    pass


# fernMode variant type for a shared-component member of DraftPursuitStopConditionsItem
class DraftPursuitStopConditionsItem_IncomingCallReceived(
    StrategyIncomingCallReceivedConditionSchema
):
    pass


# fernMode variant type for a shared-component member of DraftPursuitStopConditionsItem
class DraftPursuitStopConditionsItem_AnalysisParameter(
    StrategyAnalysisParameterConditionSchema
):
    pass


# fernMode variant type for a shared-component member of DraftPursuitStopConditionsItem
class DraftPursuitStopConditionsItem_ExternalEvent(DraftExternalEventCondition):
    pass


# Union type for DraftPursuitStopConditionsItem
# Pydantic will attempt to validate against each type in order
DraftPursuitStopConditionsItem = Union[
    StrategyCallAnsweredConditionSchema,
    StrategySmsReplyReceivedConditionSchema,
    StrategyReachedVoicemailConditionSchema,
    StrategyChatEndedConditionSchema,
    StrategyUserRespondedConditionSchema,
    StrategyIncomingChatReceivedConditionSchema,
    StrategyIncomingCallReceivedConditionSchema,
    StrategyAnalysisParameterConditionSchema,
    DraftExternalEventCondition,
]
# TypeAdapter for runtime validation of DraftPursuitStopConditionsItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftPursuitStopConditionsItem_adapter = TypeAdapter(DraftPursuitStopConditionsItem)


class DraftPursuit(BaseModel):
    """Preserve the full cadence and pending stop events during authoring.

    :param business_hours: Weekly hours policy that constrains when the automation can start outreach., defaults to None
    :type business_hours: StrategyBusinessHoursSchema, optional
    :param contact_hours: Recipient-local hours that can adjust the first eligible outreach time., defaults to None
    :type contact_hours: StrategyContactHoursSchema, optional
    :param destinations: Reference the shared recipients frozen onto a Communication sequence. Communication owns one phone recipient for Call, Chat, and Message dispatches and one email recipient for Email dispatches. Strategy mirrors that contract instead of allowing individual pursuit steps to select different recipients. Fields: phone_number_input: Required phone-number input used by every phone-based pursuit step, or ``None`` when the sequence has no such step. email_input: Required email input used by every email pursuit step, or ``None`` when the sequence has no email step.
    :type destinations: StrategyPursuitDestinationsSchema
    :param senders: Allow unfinished sender selections without falling back to another account., defaults to None
    :type senders: DraftSenders, optional
    :param steps: Ordered outreach attempts by channel. Use an empty list for an incoming-only automation and omit the outbound objective.
    :type steps: List[DraftPursuitStepsItem]
    :param stop_conditions: Any matching rule can stop remaining pursuit after completion is checked. Already-started attempts can finish. Independent actions and completion retain their own rules., defaults to None
    :type stop_conditions: List[DraftPursuitStopConditionsItem], optional
    """

    business_hours: Optional[StrategyBusinessHoursSchema] = Field(
        default=None,
        description="Weekly hours policy that constrains when the automation can start outreach.",
    )
    contact_hours: Optional[StrategyContactHoursSchema] = Field(
        default=None,
        description="Recipient-local hours that can adjust the first eligible outreach time.",
    )
    destinations: StrategyPursuitDestinationsSchema = Field(
        description="Reference the shared recipients frozen onto a Communication sequence. Communication owns one phone recipient for Call, Chat, and Message dispatches and one email recipient for Email dispatches. Strategy mirrors that contract instead of allowing individual pursuit steps to select different recipients. Fields: phone_number_input: Required phone-number input used by every phone-based pursuit step, or ``None`` when the sequence has no such step. email_input: Required email input used by every email pursuit step, or ``None`` when the sequence has no email step."
    )
    senders: Optional[DraftSenders] = Field(
        default=None,
        description="Allow unfinished sender selections without falling back to another account.",
    )
    steps: List[DraftPursuitStepsItem] = Field(
        description="Ordered outreach attempts by channel. Use an empty list for an incoming-only automation and omit the outbound objective."
    )
    stop_conditions: Optional[List[DraftPursuitStopConditionsItem]] = Field(
        default=None,
        description="Any matching rule can stop remaining pursuit after completion is checked. Already-started attempts can finish. Independent actions and completion retain their own rules.",
    )
