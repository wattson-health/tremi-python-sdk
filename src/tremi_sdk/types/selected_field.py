from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .ai_field_role_enum import AiFieldRoleEnum
from .selected_field_kind_enum import SelectedFieldKindEnum
from .channel690enum import Channel690Enum


class SelectedField(BaseModel):
    """One chosen role on a page. Labels and constraints come from the referenced node.

    :param page_ref: Request-local page reference.
    :type page_ref: str
    :param ref: Node reference within that page.
    :type ref: str
    :param role: * `source` - source * `destination` - destination
    :type role: AiFieldRoleEnum
    :param kind: * `boolean` - boolean * `checkbox` - checkbox * `date` - date * `datetime` - datetime * `email` - email * `enum` - enum * `input` - input * `integer` - integer * `number` - number * `phone_number` - phone_number * `select` - select * `string` - string * `string_list` - string_list * `textarea` - textarea * `timezone` - timezone * `url` - url
    :type kind: SelectedFieldKindEnum
    :param key: Intended workflow key. Omit when the relationship is undecided., defaults to None
    :type key: str, optional
    :param confirmed: True when the user manually confirmed this relationship. Requires a key., defaults to None
    :type confirmed: bool, optional
    :param channel: channel, defaults to None
    :type channel: Channel690Enum, optional
    :param label: Optional confirmation of the observed label. Must match the supplied page., defaults to None
    :type label: str, optional
    """

    page_ref: str = Field(description="Request-local page reference.")
    ref: str = Field(description="Node reference within that page.")
    role: AiFieldRoleEnum = Field(
        description="* `source` - source * `destination` - destination"
    )
    kind: SelectedFieldKindEnum = Field(
        description="* `boolean` - boolean * `checkbox` - checkbox * `date` - date * `datetime` - datetime * `email` - email * `enum` - enum * `input` - input * `integer` - integer * `number` - number * `phone_number` - phone_number * `select` - select * `string` - string * `string_list` - string_list * `textarea` - textarea * `timezone` - timezone * `url` - url"
    )
    key: Optional[str] = Field(
        default=None,
        description="Intended workflow key. Omit when the relationship is undecided.",
    )
    confirmed: Optional[bool] = Field(
        default=None,
        description="True when the user manually confirmed this relationship. Requires a key.",
    )
    channel: Optional[Channel690Enum] = Field(default=None)
    label: Optional[str] = Field(
        default=None,
        description="Optional confirmation of the observed label. Must match the supplied page.",
    )
