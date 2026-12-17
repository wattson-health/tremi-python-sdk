from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .strategy_pursuit_delay_schema import StrategyPursuitDelaySchema

StrategyEmailPursuitStepSchemaChannel = typing.Union[
    typing.Literal["email"], typing.Any
]


class StrategyEmailPursuitStepSchema(BaseModel):
    """Configure an email pursuit attempt. Fields: channel: Communication channel discriminator; always ``email``. subject: Interpolatable email subject. body: Interpolatable plain-text email body. cc: Optional additional-recipient templates, one email address per entry. Blank rendered entries are omitted when the run's delivery is frozen.

    :param key: Stable identifier referenced by conditions and execution records.
    :type key: str
    :param delay_from_previous_attempt: Delay an outreach step relative to the previous attempt by the specified duration., defaults to None
    :type delay_from_previous_attempt: StrategyPursuitDelaySchema, optional
    :param channel: Transport used for the communication, such as voice, AI text, SMS or email., defaults to None
    :type channel: StrategyEmailPursuitStepSchemaChannel, optional
    :param subject: Subject line of the rendered email.
    :type subject: str
    :param body: Text body delivered or prepared for this message.
    :type body: str
    :param cc: Additional recipient addresses for the email, when configured., defaults to None
    :type cc: List[str], optional
    """

    key: str = Field(
        description="Stable identifier referenced by conditions and execution records."
    )
    delay_from_previous_attempt: Optional[StrategyPursuitDelaySchema] = Field(
        default=None,
        description="Delay an outreach step relative to the previous attempt by the specified duration.",
    )
    channel: Optional[StrategyEmailPursuitStepSchemaChannel] = Field(
        default=None,
        description="Transport used for the communication, such as voice, AI text, SMS or email.",
    )
    subject: str = Field(description="Subject line of the rendered email.")
    body: str = Field(description="Text body delivered or prepared for this message.")
    cc: Optional[List[str]] = Field(
        default=None,
        description="Additional recipient addresses for the email, when configured.",
    )
