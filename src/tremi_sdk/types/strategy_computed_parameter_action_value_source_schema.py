from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

StrategyComputedParameterActionValueSourceSchemaType = typing.Union[
    typing.Literal["computed_parameter"], typing.Any
]


class StrategyComputedParameterActionValueSourceSchema(BaseModel):
    """Read a frozen built parameter, optionally selecting a property or index.

    :param type: Discriminator that selects which fields apply to this definition., defaults to None
    :type type: StrategyComputedParameterActionValueSourceSchemaType, optional
    :param parameter_key: Configured identifier of the analysis field to read.
    :type parameter_key: str
    :param json_path: Path within a JSON value used to locate a nested field., defaults to None
    :type json_path: str, optional
    """

    type: Optional[StrategyComputedParameterActionValueSourceSchemaType] = Field(
        default=None,
        description="Discriminator that selects which fields apply to this definition.",
    )
    parameter_key: str = Field(
        description="Configured identifier of the analysis field to read."
    )
    json_path: Optional[str] = Field(
        default=None,
        description="Path within a JSON value used to locate a nested field.",
    )
