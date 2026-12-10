from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

StrategyManualTriggerSchemaType = typing.Union[typing.Literal["manual"], typing.Any]


class StrategyManualTriggerSchema(BaseModel):
    """Define a trigger for a run started explicitly through the API. Tremi checks access on each run request. The trigger stores no credentials.

    :param type: Discriminator that selects which fields apply to this definition., defaults to None
    :type type: StrategyManualTriggerSchemaType, optional
    """

    type: Optional[StrategyManualTriggerSchemaType] = Field(
        default=None,
        description="Discriminator that selects which fields apply to this definition.",
    )
