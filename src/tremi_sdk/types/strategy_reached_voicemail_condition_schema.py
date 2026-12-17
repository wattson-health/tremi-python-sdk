from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

StrategyReachedVoicemailConditionSchemaType = typing.Union[
    typing.Literal["reached_voicemail"], typing.Any
]


class StrategyReachedVoicemailConditionSchema(BaseModel):
    """Match a voicemail disconnection or an explicit voicemail observation on a terminal call. A false result leaves human participation uncertain. This condition can be true on the same attempt as call_answered.

    :param type: Condition discriminator. Always `reached_voicemail`., defaults to None
    :type type: StrategyReachedVoicemailConditionSchemaType, optional
    :param step_keys: Optional Call step keys. Include inbound_conversation to use this run's incoming Call., defaults to None
    :type step_keys: List[str], optional
    """

    type: Optional[StrategyReachedVoicemailConditionSchemaType] = Field(
        default=None, description="Condition discriminator. Always `reached_voicemail`."
    )
    step_keys: Optional[List[str]] = Field(
        default=None,
        description="Optional Call step keys. Include inbound_conversation to use this run's incoming Call.",
    )
