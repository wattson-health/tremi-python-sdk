from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .population_input_state_state_enum import PopulationInputStateStateEnum


class PopulationInputState(BaseModel):
    """Current state of an input slot without its raw or typed value.

    :param key: Requested input key.
    :type key: str
    :param state: * `blank` - blank * `filled` - filled * `manual` - manual * `cleared` - cleared * `locked` - locked
    :type state: PopulationInputStateStateEnum
    """

    key: str = Field(description="Requested input key.")
    state: PopulationInputStateStateEnum = Field(
        description="* `blank` - blank * `filled` - filled * `manual` - manual * `cleared` - cleared * `locked` - locked"
    )
