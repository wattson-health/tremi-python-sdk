from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .create_resource_choice import CreateResourceChoice

LaterResourceChoiceMode = typing.Union[typing.Literal["later"], typing.Any]


class LaterResourceChoice(BaseModel):
    """Pause setup while retaining typed creation answers for resumption.

    :param mode: Scheduling, authentication, or execution option selected for this setting., defaults to None
    :type mode: LaterResourceChoiceMode, optional
    :param pending_create: Whether preparation still needs to create a selected resource., defaults to None
    :type pending_create: CreateResourceChoice, optional
    """

    mode: Optional[LaterResourceChoiceMode] = Field(
        default=None,
        description="Scheduling, authentication, or execution option selected for this setting.",
    )
    pending_create: Optional[CreateResourceChoice] = Field(
        default=None,
        description="Whether preparation still needs to create a selected resource.",
    )
