from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

StrategyChatEndedConditionSchemaType = typing.Union[
    typing.Literal["chat_ended"], typing.Any
]


class StrategyChatEndedConditionSchema(BaseModel):
    """Match when a two-way chat becomes terminal, regardless of human participation. Filter by Chat step keys or explicitly include ``inbound_conversation`` to use this run's own incoming Chat. An empty list retains unfiltered matching.

    :param type: Condition discriminator. Always `chat_ended`., defaults to None
    :type type: StrategyChatEndedConditionSchemaType, optional
    :param step_keys: Optional Chat step keys. Include inbound_conversation to use this run's incoming Chat., defaults to None
    :type step_keys: List[str], optional
    """

    type: Optional[StrategyChatEndedConditionSchemaType] = Field(
        default=None, description="Condition discriminator. Always `chat_ended`."
    )
    step_keys: Optional[List[str]] = Field(
        default=None,
        description="Optional Chat step keys. Include inbound_conversation to use this run's incoming Chat.",
    )
