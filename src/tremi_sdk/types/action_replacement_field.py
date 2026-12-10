from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .value_type_enum import ValueTypeEnum


class ActionReplacementField(BaseModel):
    """A grouped dependent value with frozen descriptive type guidance.

    :param path: Path to the affected configuration field or value inside the relevant document.
    :type path: str
    :param label: Human-readable name shown beside this resource or choice.
    :type label: str
    :param value_type: * `string` - string * `number` - number * `boolean` - boolean * `json` - json
    :type value_type: ValueTypeEnum
    :param consumers: Automations that reference this configurable dependency.
    :type consumers: List[str]
    """

    path: str = Field(
        description="Path to the affected configuration field or value inside the relevant document."
    )
    label: str = Field(
        description="Human-readable name shown beside this resource or choice."
    )
    value_type: ValueTypeEnum = Field(
        description="* `string` - string * `number` - number * `boolean` - boolean * `json` - json"
    )
    consumers: List[str] = Field(
        description="Automations that reference this configurable dependency."
    )
