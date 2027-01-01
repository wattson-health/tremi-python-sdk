from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .public_automation_input_type_enum import PublicAutomationInputTypeEnum


class FieldDefinition(BaseModel):
    """An unsaved or locally selected input descriptor, distinct from a persisted automation.

    :param key: Stable input or finding key.
    :type key: str
    :param label: Visible field label.
    :type label: str
    :param type: * `string` - string * `integer` - integer * `number` - number * `boolean` - boolean * `date` - date * `datetime` - datetime * `timezone` - timezone * `phone_number` - phone_number * `email` - email * `url` - url * `enum` - enum * `string_list` - string_list
    :type type: PublicAutomationInputTypeEnum
    :param description: Guidance for interpreting this field., defaults to None
    :type description: str, optional
    :param choices: Permitted values in display order for a choice field., defaults to None
    :type choices: List[str], optional
    """

    key: str = Field(description="Stable input or finding key.")
    label: str = Field(description="Visible field label.")
    type: PublicAutomationInputTypeEnum = Field(
        description="* `string` - string * `integer` - integer * `number` - number * `boolean` - boolean * `date` - date * `datetime` - datetime * `timezone` - timezone * `phone_number` - phone_number * `email` - email * `url` - url * `enum` - enum * `string_list` - string_list"
    )
    description: Optional[str] = Field(
        default=None, description="Guidance for interpreting this field."
    )
    choices: Optional[List[str]] = Field(
        default=None,
        description="Permitted values in display order for a choice field.",
    )
