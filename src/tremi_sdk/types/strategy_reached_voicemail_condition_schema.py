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
    """Match a terminal phone attempt with an explicit voicemail report.

    :param type: Condition discriminator. Always `call_answered`., defaults to None
    :type type: StrategyReachedVoicemailConditionSchemaType, optional
    :param step_keys: Configured outreach steps to which this condition applies., defaults to None
    :type step_keys: List[str], optional
    """

    type: Optional[StrategyReachedVoicemailConditionSchemaType] = Field(
        default=None, description="Condition discriminator. Always `call_answered`."
    )
    step_keys: Optional[List[str]] = Field(
        default=None,
        description="Configured outreach steps to which this condition applies.",
    )
