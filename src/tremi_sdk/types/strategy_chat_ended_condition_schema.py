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
    """Match when an applicable two-way Retell chat reaches its terminal event. ``step_keys`` follows the same filtering semantics as call-answer conditions, but every referenced step must use the ``chat`` channel.

    :param type: Condition discriminator. Always `call_answered`., defaults to None
    :type type: StrategyChatEndedConditionSchemaType, optional
    :param step_keys: Configured outreach steps to which this condition applies., defaults to None
    :type step_keys: List[str], optional
    """

    type: Optional[StrategyChatEndedConditionSchemaType] = Field(
        default=None, description="Condition discriminator. Always `call_answered`."
    )
    step_keys: Optional[List[str]] = Field(
        default=None,
        description="Configured outreach steps to which this condition applies.",
    )
