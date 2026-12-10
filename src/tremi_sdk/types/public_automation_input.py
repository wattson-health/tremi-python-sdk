from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .public_automation_input_type_enum import PublicAutomationInputTypeEnum


class PublicAutomationInput(BaseModel):
    """Describe one exact field of the selected automation's published input contract.

    :param key: Stable machine-readable key referenced by related configuration or lookups.
    :type key: str
    :param label: Human-readable name shown beside this resource or choice.
    :type label: str
    :param description: Human-readable explanation displayed with this resource in the catalog or dashboard., defaults to None
    :type description: str, optional
    :param type: * `string` - string * `integer` - integer * `number` - number * `boolean` - boolean * `date` - date * `datetime` - datetime * `timezone` - timezone * `phone_number` - phone_number * `email` - email * `url` - url * `enum` - enum * `string_list` - string_list
    :type type: PublicAutomationInputTypeEnum
    :param required: Whether the user must supply this input or property to finish setup or execution., defaults to None
    :type required: bool, optional
    :param choices: Allowed values when the field or input uses a fixed set of options., defaults to None
    :type choices: List[str], optional
    :param sensitive: Whether the value is marked for masking in applicable views., defaults to None
    :type sensitive: bool, optional
    """

    key: str = Field(
        description="Stable machine-readable key referenced by related configuration or lookups."
    )
    label: str = Field(
        description="Human-readable name shown beside this resource or choice."
    )
    description: Optional[str] = Field(
        default=None,
        description="Human-readable explanation displayed with this resource in the catalog or dashboard.",
    )
    type: PublicAutomationInputTypeEnum = Field(
        description="* `string` - string * `integer` - integer * `number` - number * `boolean` - boolean * `date` - date * `datetime` - datetime * `timezone` - timezone * `phone_number` - phone_number * `email` - email * `url` - url * `enum` - enum * `string_list` - string_list"
    )
    required: Optional[bool] = Field(
        default=None,
        description="Whether the user must supply this input or property to finish setup or execution.",
    )
    choices: Optional[List[str]] = Field(
        default=None,
        description="Allowed values when the field or input uses a fixed set of options.",
    )
    sensitive: Optional[bool] = Field(
        default=None,
        description="Whether the value is marked for masking in applicable views.",
    )
