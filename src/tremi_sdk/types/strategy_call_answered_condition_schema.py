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
    """Match when a recipient answers an applicable phone pursuit step. Fields: type: Condition discriminator; always ``call_answered``. step_keys: Optional phone-step filter. Empty means any phone step.

    :param type: Condition discriminator. Always `call_answered`., defaults to None
    :type type: StrategyCallAnsweredConditionSchemaType, optional
    :param step_keys: Configured outreach steps to which this condition applies., defaults to None
    :type step_keys: List[str], optional
    """

    type: Optional[StrategyCallAnsweredConditionSchemaType] = Field(
        default=None, description="Condition discriminator. Always `call_answered`."
    )
    step_keys: Optional[List[str]] = Field(
        default=None,
        description="Configured outreach steps to which this condition applies.",
    )
