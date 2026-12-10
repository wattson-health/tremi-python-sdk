from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .field_enum import FieldEnum

StrategyWorkflowContextValueSourceSchemaType = typing.Union[
    typing.Literal["workflow_context"], typing.Any
]


class StrategyWorkflowContextValueSourceSchema(BaseModel):
    """Read trusted chain/settings values or observed conversation outcomes. User responded is nullable when no completed chat reports a response flag. Outcome booleans aggregate this run's attempts, never unrelated workflows.

    :param type: Discriminator that selects which fields apply to this definition., defaults to None
    :type type: StrategyWorkflowContextValueSourceSchemaType, optional
    :param field: field
    :type field: FieldEnum
    """

    type: Optional[StrategyWorkflowContextValueSourceSchemaType] = Field(
        default=None,
        description="Discriminator that selects which fields apply to this definition.",
    )
    field: FieldEnum
