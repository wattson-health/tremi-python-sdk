from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

StrategyUserRespondedConditionSchemaType = typing.Union[
    typing.Literal["user_responded"], typing.Any
]


class StrategyUserRespondedConditionSchema(BaseModel):
    """Compare a terminal Chat's explicit human-response flag. Unknown matches neither choice. Missing flags are unknown and never match either boolean choice.

    :param type: Condition discriminator. Always `user_responded`., defaults to None
    :type type: StrategyUserRespondedConditionSchemaType, optional
    :param step_keys: Optional Chat step keys. Include inbound_conversation to use this run's incoming Chat., defaults to None
    :type step_keys: List[str], optional
    :param value: Value supplied for this field, interpreted according to its declared type.
    :type value: bool
    """

    type: Optional[StrategyUserRespondedConditionSchemaType] = Field(
        default=None, description="Condition discriminator. Always `user_responded`."
    )
    step_keys: Optional[List[str]] = Field(
        default=None,
        description="Optional Chat step keys. Include inbound_conversation to use this run's incoming Chat.",
    )
    value: bool = Field(
        description="Value supplied for this field, interpreted according to its declared type."
    )
