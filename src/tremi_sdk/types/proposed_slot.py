from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .population_offer import PopulationOffer

ProposedSlotState = typing.Union[typing.Literal["proposed"], typing.Any]


class ProposedSlot(BaseModel):
    """An input slot with one or more valid offers.

    :param key: Input key from the requested row.
    :type key: str
    :param state: At least one source proposal is available.
    :type state: ProposedSlotState
    :param offers: Primary, alternative and review offers when available.
    :type offers: List[PopulationOffer]
    """

    key: str = Field(description="Input key from the requested row.")
    state: ProposedSlotState = Field(
        default="proposed", description="At least one source proposal is available."
    )
    offers: List[PopulationOffer] = Field(
        description="Primary, alternative and review offers when available."
    )
