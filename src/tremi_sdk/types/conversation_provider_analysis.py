from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .user_sentiment_enum import UserSentimentEnum


class ConversationProviderAnalysis(BaseModel):
    """Allowlisted observations from Retell. These do not establish business success.

    :param in_voicemail: Call-only provider voicemail observation. Null when missing or malformed., defaults to None
    :type in_voicemail: bool, optional
    :param call_summary: Full provider-authored call summary, when stored and permitted., defaults to None
    :type call_summary: str, optional
    :param short_summary: Short call summary from the provider's custom analysis, when stored and permitted., defaults to None
    :type short_summary: str, optional
    :param very_short_summary: Very short call summary from the provider's custom analysis, when stored and permitted., defaults to None
    :type very_short_summary: str, optional
    :param chat_summary: Provider-authored chat summary, when stored and permitted., defaults to None
    :type chat_summary: str, optional
    :param call_successful: Whether Retell assessed this call as successful. Null when unreported or malformed., defaults to None
    :type call_successful: bool, optional
    :param chat_successful: Whether Retell assessed this chat as successful. Null when unreported or malformed., defaults to None
    :type chat_successful: bool, optional
    :param user_sentiment: * `Positive` - Positive * `Negative` - Negative * `Neutral` - Neutral * `Unknown` - Unknown, defaults to None
    :type user_sentiment: UserSentimentEnum, optional
    """

    in_voicemail: Optional[bool] = Field(
        default=None,
        description="Call-only provider voicemail observation. Null when missing or malformed.",
    )
    call_summary: Optional[str] = Field(
        default=None,
        description="Full provider-authored call summary, when stored and permitted.",
    )
    short_summary: Optional[str] = Field(
        default=None,
        description="Short call summary from the provider's custom analysis, when stored and permitted.",
    )
    very_short_summary: Optional[str] = Field(
        default=None,
        description="Very short call summary from the provider's custom analysis, when stored and permitted.",
    )
    chat_summary: Optional[str] = Field(
        default=None,
        description="Provider-authored chat summary, when stored and permitted.",
    )
    call_successful: Optional[bool] = Field(
        default=None,
        description="Whether Retell assessed this call as successful. Null when unreported or malformed.",
    )
    chat_successful: Optional[bool] = Field(
        default=None,
        description="Whether Retell assessed this chat as successful. Null when unreported or malformed.",
    )
    user_sentiment: Optional[UserSentimentEnum] = Field(
        default=None,
        description="* `Positive` - Positive * `Negative` - Negative * `Neutral` - Neutral * `Unknown` - Unknown",
    )
