from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .create_resource_choice import CreateResourceChoice

ExistingResourceChoiceMode = typing.Union[typing.Literal["existing"], typing.Any]


class ExistingResourceChoice(BaseModel):
    """Select an existing resource, retaining optional unfinished creation answers.

    :param mode: Scheduling, authentication, or execution option selected for this setting., defaults to None
    :type mode: ExistingResourceChoiceMode, optional
    :param resource_id: Identifier of the selected organization-owned setup resource.
    :type resource_id: str
    :param pending_create: Whether preparation still needs to create a selected resource., defaults to None
    :type pending_create: CreateResourceChoice, optional
    """

    mode: Optional[ExistingResourceChoiceMode] = Field(
        default=None,
        description="Scheduling, authentication, or execution option selected for this setting.",
    )
    resource_id: str = Field(
        description="Identifier of the selected organization-owned setup resource."
    )
    pending_create: Optional[CreateResourceChoice] = Field(
        default=None,
        description="Whether preparation still needs to create a selected resource.",
    )
