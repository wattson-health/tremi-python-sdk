from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

StrategyNumberAgentObjectiveSchemaType = typing.Union[
    typing.Literal["number_agent"], typing.Any
]


class StrategyNumberAgentObjectiveSchema(BaseModel):
    """Select an app-created organization agent; live versions resolve at admission.

    :param type: Discriminator that selects which fields apply to this definition., defaults to None
    :type type: StrategyNumberAgentObjectiveSchemaType, optional
    :param number_agent_id: ID of the provider agent currently assigned to the selected phone number.
    :type number_agent_id: str
    """

    type: Optional[StrategyNumberAgentObjectiveSchemaType] = Field(
        default=None,
        description="Discriminator that selects which fields apply to this definition.",
    )
    number_agent_id: str = Field(
        description="ID of the provider agent currently assigned to the selected phone number."
    )
