from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

StrategyWorkflowDetailUrlActionValueSourceSchemaType = typing.Union[
    typing.Literal["workflow_detail_url"], typing.Any
]


class StrategyWorkflowDetailUrlActionValueSourceSchema(BaseModel):
    """Supply the authenticated URL of this run's linked Communication workflow. No author-supplied identifier is accepted; ownership comes from the executing Strategy run. The value is available before any conversation is created.

    :param type: Discriminator that selects which fields apply to this definition., defaults to None
    :type type: StrategyWorkflowDetailUrlActionValueSourceSchemaType, optional
    """

    type: Optional[StrategyWorkflowDetailUrlActionValueSourceSchemaType] = Field(
        default=None,
        description="Discriminator that selects which fields apply to this definition.",
    )
