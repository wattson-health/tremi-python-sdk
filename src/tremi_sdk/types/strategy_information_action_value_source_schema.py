from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

StrategyInformationActionValueSourceSchemaType = typing.Union[
    typing.Literal["information"], typing.Any
]


class StrategyInformationActionValueSourceSchema(BaseModel):
    """Read a typed value from this action's nonrecursive information registry.

    :param type: Discriminator that selects which fields apply to this definition., defaults to None
    :type type: StrategyInformationActionValueSourceSchemaType, optional
    :param alias: Name used to refer to this value in mappings or templates.
    :type alias: str
    """

    type: Optional[StrategyInformationActionValueSourceSchemaType] = Field(
        default=None,
        description="Discriminator that selects which fields apply to this definition.",
    )
    alias: str = Field(
        description="Name used to refer to this value in mappings or templates."
    )
