from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel

CreateResourceChoiceMode = typing.Union[typing.Literal["create"], typing.Any]


class CreateResourceChoice(BaseModel):
    """Retain partially entered configuration until the user finishes setup. ready requests provider validation and draft creation on the next workflow save. configuration_state_id is local and never enters recipe exports.

    :param mode: Scheduling, authentication, or execution option selected for this setting., defaults to None
    :type mode: CreateResourceChoiceMode, optional
    :param name: Display name used to identify the selected resource to a person.
    :type name: str
    :param configured_properties: Values supplied for the selected component's configurable properties., defaults to None
    :type configured_properties: Dict[str, Any], optional
    :param configured_property_labels: Display labels saved for the selected option values., defaults to None
    :type configured_property_labels: Dict[str, str], optional
    :param configuration_state_id: Provider state token that links dependent option lookups to the configuration being edited., defaults to None
    :type configuration_state_id: str, optional
    :param ready: Whether this configuration is ready for the requested operation., defaults to None
    :type ready: bool, optional
    """

    mode: Optional[CreateResourceChoiceMode] = Field(
        default=None,
        description="Scheduling, authentication, or execution option selected for this setting.",
    )
    name: str = Field(
        description="Display name used to identify the selected resource to a person."
    )
    configured_properties: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Values supplied for the selected component's configurable properties.",
    )
    configured_property_labels: Optional[Dict[str, str]] = Field(
        default=None, description="Display labels saved for the selected option values."
    )
    configuration_state_id: Optional[str] = Field(
        default=None,
        description="Provider state token that links dependent option lookups to the configuration being edited.",
    )
    ready: Optional[bool] = Field(
        default=None,
        description="Whether this configuration is ready for the requested operation.",
    )
