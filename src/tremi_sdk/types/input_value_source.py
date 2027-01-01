from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

InputValueSourceType = typing.Union[typing.Literal["run_input"], typing.Any]


class InputValueSource(BaseModel):
    """Use a declared input without supplying its value.

    :param type: Read a declared run input.
    :type type: InputValueSourceType
    :param input_key: Exact key of the declared input.
    :type input_key: str
    """

    type: InputValueSourceType = Field(
        default="run_input", description="Read a declared run input."
    )
    input_key: str = Field(description="Exact key of the declared input.")
