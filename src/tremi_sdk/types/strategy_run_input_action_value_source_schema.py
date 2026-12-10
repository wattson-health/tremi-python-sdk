from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

StrategyRunInputActionValueSourceSchemaType = typing.Union[
    typing.Literal["run_input"], typing.Any
]


class StrategyRunInputActionValueSourceSchema(BaseModel):
    """Populate a completion-action property from a normalized run input. Fields: type: Value-source discriminator; always ``run_input``. input_key: Declared Strategy input whose captured value should be passed.

    :param type: Value-source discriminator. Always `run_input`., defaults to None
    :type type: StrategyRunInputActionValueSourceSchemaType, optional
    :param input_key: Key of the declared automation input that supplies this value.
    :type input_key: str
    """

    type: Optional[StrategyRunInputActionValueSourceSchemaType] = Field(
        default=None, description="Value-source discriminator. Always `run_input`."
    )
    input_key: str = Field(
        description="Key of the declared automation input that supplies this value."
    )
