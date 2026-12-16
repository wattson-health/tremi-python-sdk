from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .conversation_provider_type_enum import ConversationProviderTypeEnum
from .event_enum import EventEnum
from .conversation_provider_status_enum import ConversationProviderStatusEnum
from .disconnection_reason_enum import DisconnectionReasonEnum
from .conversation_provider_analysis import ConversationProviderAnalysis


class ConversationProvider(BaseModel):
    """Provider lifecycle and evidence stored for the exact Call or Chat.

    :param type: * `retell` - retell
    :type type: ConversationProviderTypeEnum
    :param event: * `call_started` - call_started * `call_ended` - call_ended * `call_analyzed` - call_analyzed * `chat_started` - chat_started * `chat_ended` - chat_ended * `chat_analyzed` - chat_analyzed
    :type event: EventEnum
    :param status: * `registered` - registered * `ongoing` - ongoing * `ended` - ended * `error` - error * `not_connected` - not_connected
    :type status: ConversationProviderStatusEnum
    :param started_at: Provider conversation start time, if captured.
    :type started_at: str
    :param ended_at: Provider conversation end time, if captured.
    :type ended_at: str
    :param duration_ms: Duration in milliseconds, reported for calls and derived from valid chat start and end times.
    :type duration_ms: int
    :param disconnection_reason: Recorded reason a call disconnected. Null when unreported. This field is not a native condition. * `user_hangup` - User hangup * `agent_hangup` - Agent hangup * `call_transfer` - Call transfer * `voicemail_reached` - Voicemail reached * `ivr_reached` - IVR reached * `inactivity` - Inactivity * `max_duration_reached` - Max duration reached * `dial_busy` - Dial busy * `dial_failed` - Dial failed * `dial_no_answer` - Dial no answer * `invalid_destination` - Invalid destination * `telephony_provider_permission_denied` - Telephony provider permission denied * `telephony_provider_unavailable` - Telephony provider unavailable * `sip_routing_error` - Sip routing error * `marked_as_spam` - Marked as spam * `user_declined` - User declined * `concurrency_limit_reached` - Concurrency limit reached * `no_concurrency_fallback` - No concurrency fallback * `no_valid_payment` - No valid payment * `scam_detected` - Scam detected * `error_llm_websocket_open` - Error llm websocket open * `error_llm_websocket_lost_connection` - Error llm websocket lost connection * `error_llm_websocket_runtime` - Error llm websocket runtime * `error_llm_websocket_corrupt_payload` - Error llm websocket corrupt payload * `error_no_audio_received` - Error no audio received * `error_asr` - Error asr * `error_retell` - Error retell * `error_unknown` - Error unknown * `error_user_not_joined` - Error user not joined * `registered_call_timeout` - Registered call timeout, defaults to None
    :type disconnection_reason: DisconnectionReasonEnum, optional
    :param transfer_ended_at: Provider timestamp for the end of a call transfer, when recorded., defaults to None
    :type transfer_ended_at: str, optional
    :param has_human_response: Chat-only explicit provider response observation. Null when unreported or malformed., defaults to None
    :type has_human_response: bool, optional
    :param analysis: Allowed provider observations for the attempt, or null when none were reported.
    :type analysis: ConversationProviderAnalysis
    """

    type: ConversationProviderTypeEnum = Field(
        default="retell", description="* `retell` - retell"
    )
    event: EventEnum = Field(
        description="* `call_started` - call_started * `call_ended` - call_ended * `call_analyzed` - call_analyzed * `chat_started` - chat_started * `chat_ended` - chat_ended * `chat_analyzed` - chat_analyzed"
    )
    status: ConversationProviderStatusEnum = Field(
        description="* `registered` - registered * `ongoing` - ongoing * `ended` - ended * `error` - error * `not_connected` - not_connected"
    )
    started_at: Optional[str] = Field(
        description="Provider conversation start time, if captured."
    )
    ended_at: Optional[str] = Field(
        description="Provider conversation end time, if captured."
    )
    duration_ms: Optional[int] = Field(
        description="Duration in milliseconds, reported for calls and derived from valid chat start and end times."
    )
    disconnection_reason: Optional[DisconnectionReasonEnum] = Field(
        default=None,
        description="Recorded reason a call disconnected. Null when unreported. This field is not a native condition. * `user_hangup` - User hangup * `agent_hangup` - Agent hangup * `call_transfer` - Call transfer * `voicemail_reached` - Voicemail reached * `ivr_reached` - IVR reached * `inactivity` - Inactivity * `max_duration_reached` - Max duration reached * `dial_busy` - Dial busy * `dial_failed` - Dial failed * `dial_no_answer` - Dial no answer * `invalid_destination` - Invalid destination * `telephony_provider_permission_denied` - Telephony provider permission denied * `telephony_provider_unavailable` - Telephony provider unavailable * `sip_routing_error` - Sip routing error * `marked_as_spam` - Marked as spam * `user_declined` - User declined * `concurrency_limit_reached` - Concurrency limit reached * `no_concurrency_fallback` - No concurrency fallback * `no_valid_payment` - No valid payment * `scam_detected` - Scam detected * `error_llm_websocket_open` - Error llm websocket open * `error_llm_websocket_lost_connection` - Error llm websocket lost connection * `error_llm_websocket_runtime` - Error llm websocket runtime * `error_llm_websocket_corrupt_payload` - Error llm websocket corrupt payload * `error_no_audio_received` - Error no audio received * `error_asr` - Error asr * `error_retell` - Error retell * `error_unknown` - Error unknown * `error_user_not_joined` - Error user not joined * `registered_call_timeout` - Registered call timeout",
    )
    transfer_ended_at: Optional[str] = Field(
        default=None,
        description="Provider timestamp for the end of a call transfer, when recorded.",
    )
    has_human_response: Optional[bool] = Field(
        default=None,
        description="Chat-only explicit provider response observation. Null when unreported or malformed.",
    )
    analysis: Optional[ConversationProviderAnalysis] = Field(
        description="Allowed provider observations for the attempt, or null when none were reported."
    )
