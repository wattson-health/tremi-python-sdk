from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

StrategyActionResultValueSourceSchemaType = typing.Union[
    typing.Literal["action_result"], typing.Any
]


class StrategyActionResultValueSourceSchema(BaseModel):
    """Read earlier successful output or an explicitly supplied manual-skip result.

    :param type: Discriminator that selects which fields apply to this definition., defaults to None
    :type type: StrategyActionResultValueSourceSchemaType, optional
    :param action_key: Key of an action in the automation's configuration.
    :type action_key: str
    :param json_path: Path within a JSON value used to locate a nested field.
    :type json_path: str
    """

    type: Optional[StrategyActionResultValueSourceSchemaType] = Field(
        default=None,
        description="Discriminator that selects which fields apply to this definition.",
    )
    action_key: str = Field(
        description="Key of an action in the automation's configuration."
    )
    json_path: str = Field(
        description="Path within a JSON value used to locate a nested field."
    )
