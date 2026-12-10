from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .strategy_pursuit_delay_schema import StrategyPursuitDelaySchema

StrategyMessagePursuitStepSchemaChannel = typing.Union[
    typing.Literal["message"], typing.Any
]


class StrategyMessagePursuitStepSchema(BaseModel):
    """Configure a one-way SMS pursuit attempt. Fields: channel: Communication channel discriminator; always ``message``. body: Interpolatable SMS body.

    :param key: Stable identifier referenced by conditions and execution records.
    :type key: str
    :param delay_from_previous_attempt: Reuse Communication's delay contract under a Strategy schema identity. A distinct class name prevents OpenAPI component-name collisions between Communication's DRF-generated serializer and Strategy's full Pydantic schema while preserving the exact validated field shape., defaults to None
    :type delay_from_previous_attempt: StrategyPursuitDelaySchema, optional
    :param channel: Transport used for the communication, such as voice, AI text, SMS or email., defaults to None
    :type channel: StrategyMessagePursuitStepSchemaChannel, optional
    :param body: Text body delivered or prepared for this message.
    :type body: str
    """

    key: str = Field(
        description="Stable identifier referenced by conditions and execution records."
    )
    delay_from_previous_attempt: Optional[StrategyPursuitDelaySchema] = Field(
        default=None,
        description="Reuse Communication's delay contract under a Strategy schema identity. A distinct class name prevents OpenAPI component-name collisions between Communication's DRF-generated serializer and Strategy's full Pydantic schema while preserving the exact validated field shape.",
    )
    channel: Optional[StrategyMessagePursuitStepSchemaChannel] = Field(
        default=None,
        description="Transport used for the communication, such as voice, AI text, SMS or email.",
    )
    body: str = Field(description="Text body delivered or prepared for this message.")
