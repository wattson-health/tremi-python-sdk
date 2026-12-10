from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel
from .strategy_pursuit_delay_schema import StrategyPursuitDelaySchema
from .strategy_prompt_fields_schema import StrategyPromptFieldsSchema

StrategyChatPursuitStepSchemaChannel = typing.Union[typing.Literal["chat"], typing.Any]


class StrategyChatPursuitStepSchema(BaseModel):
    """Configure a two-way Retell chat pursuit attempt over SMS transport. Chat is intentionally distinct from one-way ``message`` and requires an objective plus a sequence-level phone destination. Fields: channel: Communication channel discriminator; always ``chat``. variables: Per-step Retell variables whose values interpolate run inputs.

    :param key: Stable identifier referenced by conditions and execution records.
    :type key: str
    :param delay_from_previous_attempt: Reuse Communication's delay contract under a Strategy schema identity. A distinct class name prevents OpenAPI component-name collisions between Communication's DRF-generated serializer and Strategy's full Pydantic schema while preserving the exact validated field shape., defaults to None
    :type delay_from_previous_attempt: StrategyPursuitDelaySchema, optional
    :param channel: Transport used for the communication, such as voice, AI text, SMS or email., defaults to None
    :type channel: StrategyChatPursuitStepSchemaChannel, optional
    :param variables: Named values supplied to the provider at the start of the outreach., defaults to None
    :type variables: Dict[str, str], optional
    :param prompt_fields: Named inputs used to assemble the agent's instructions., defaults to None
    :type prompt_fields: StrategyPromptFieldsSchema, optional
    """

    key: str = Field(
        description="Stable identifier referenced by conditions and execution records."
    )
    delay_from_previous_attempt: Optional[StrategyPursuitDelaySchema] = Field(
        default=None,
        description="Reuse Communication's delay contract under a Strategy schema identity. A distinct class name prevents OpenAPI component-name collisions between Communication's DRF-generated serializer and Strategy's full Pydantic schema while preserving the exact validated field shape.",
    )
    channel: Optional[StrategyChatPursuitStepSchemaChannel] = Field(
        default=None,
        description="Transport used for the communication, such as voice, AI text, SMS or email.",
    )
    variables: Optional[Dict[str, str]] = Field(
        default=None,
        description="Named values supplied to the provider at the start of the outreach.",
    )
    prompt_fields: Optional[StrategyPromptFieldsSchema] = Field(
        default=None,
        description="Named inputs used to assemble the agent's instructions.",
    )
