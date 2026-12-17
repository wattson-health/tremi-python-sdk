from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

StrategyCallAnsweredConditionSchemaType = typing.Union[
    typing.Literal["call_answered"], typing.Any
]


class StrategyCallAnsweredConditionSchema(BaseModel):
    """Match a terminal call classified as answered. Voicemail can also be true. Use analysis to establish human participation. User hangup, agent hangup, transfer, inactivity and maximum duration count as answered. Use explicit analysis evidence to establish human participation. Fields: type: Condition discriminator; always ``call_answered``. step_keys: Filter by the authored Call steps or explicitly include ``inbound_conversation`` for this run's own incoming Call. Empty follows the unfiltered Call rule, including eligible correlated activity for earlier runs.

    :param type: Condition discriminator. Always `call_answered`., defaults to None
    :type type: StrategyCallAnsweredConditionSchemaType, optional
    :param step_keys: Optional Call step keys. Include inbound_conversation to use this run's incoming Call., defaults to None
    :type step_keys: List[str], optional
    """

    type: Optional[StrategyCallAnsweredConditionSchemaType] = Field(
        default=None, description="Condition discriminator. Always `call_answered`."
    )
    step_keys: Optional[List[str]] = Field(
        default=None,
        description="Optional Call step keys. Include inbound_conversation to use this run's incoming Call.",
    )
