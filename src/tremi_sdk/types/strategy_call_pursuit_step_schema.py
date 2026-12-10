from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .strategy_pursuit_delay_schema import StrategyPursuitDelaySchema
from .strategy_prompt_fields_schema import StrategyPromptFieldsSchema

StrategyCallPursuitStepSchemaChannel = typing.Union[typing.Literal["call"], typing.Any]


class StrategyCallPursuitStepSchema(BaseModel):
    """Configure a Retell phone-call pursuit attempt. Call steps require an objective and a sequence-level phone destination. Fields: channel: Communication channel discriminator; always ``call``. variables: Per-step Retell variables whose values interpolate run inputs. transfer_number: Optional managed-agent transfer destination template.

    :param key: Stable identifier referenced by conditions and execution records.
    :type key: str
    :param delay_from_previous_attempt: Reuse Communication's delay contract under a Strategy schema identity. A distinct class name prevents OpenAPI component-name collisions between Communication's DRF-generated serializer and Strategy's full Pydantic schema while preserving the exact validated field shape., defaults to None
    :type delay_from_previous_attempt: StrategyPursuitDelaySchema, optional
    :param channel: Transport used for the communication, such as voice, AI text, SMS or email., defaults to None
    :type channel: StrategyCallPursuitStepSchemaChannel, optional
    :param variables: Named values supplied to the provider at the start of the outreach., defaults to None
    :type variables: Dict[str, str], optional
    :param prompt_fields: Named inputs used to assemble the agent's instructions., defaults to None
    :type prompt_fields: StrategyPromptFieldsSchema, optional
    :param transfer_number: Phone number to which the agent may transfer the call., defaults to None
    :type transfer_number: str, optional
    """

    key: str = Field(
        description="Stable identifier referenced by conditions and execution records."
    )
    delay_from_previous_attempt: Optional[StrategyPursuitDelaySchema] = Field(
        default=None,
        description="Reuse Communication's delay contract under a Strategy schema identity. A distinct class name prevents OpenAPI component-name collisions between Communication's DRF-generated serializer and Strategy's full Pydantic schema while preserving the exact validated field shape.",
    )
    channel: Optional[StrategyCallPursuitStepSchemaChannel] = Field(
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
    transfer_number: Optional[str] = Field(
        default=None,
        description="Phone number to which the agent may transfer the call.",
    )
