from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .page_node_kind_enum import PageNodeKindEnum
from .control_type_enum import ControlTypeEnum


class RecordDiscoveryNode(BaseModel):
    """Describe ordered structure and associated labels without revealing captured values.

    :param ref: Unique within this page, independent of its text.
    :type ref: str
    :param parent: Earlier enclosing node reference on this page., defaults to None
    :type parent: str, optional
    :param kind: * `section` - section * `group` - group * `heading` - heading * `text` - text * `status` - status * `warning` - warning * `list` - list * `item` - item * `table` - table * `row` - row * `header` - header * `cell` - cell * `navigation` - navigation * `link` - link * `button` - button * `control` - control
    :type kind: PageNodeKindEnum
    :param label: Associated control or field label., defaults to None
    :type label: str, optional
    :param role: Observed accessibility role., defaults to None
    :type role: str, optional
    :param accessible_name: Accessible name if distinct from the visible label., defaults to None
    :type accessible_name: str, optional
    :param headers: Earlier header references associated with this cell., defaults to None
    :type headers: List[str], optional
    :param control_type: * `input` - input * `text` - text * `textarea` - textarea * `select` - select * `checkbox` - checkbox * `radio` - radio * `number` - number * `date` - date * `time` - time * `datetime-local` - datetime-local * `email` - email * `tel` - tel * `url` - url * `search` - search * `range` - range * `color` - color * `month` - month * `week` - week * `combobox` - combobox * `switch` - switch * `contenteditable` - contenteditable * `other` - other, defaults to None
    :type control_type: ControlTypeEnum, optional
    :param editable: Whether this control can be edited., defaults to None
    :type editable: bool, optional
    :param disabled: Whether this control is disabled., defaults to None
    :type disabled: bool, optional
    :param required: Whether a value is required., defaults to None
    :type required: bool, optional
    :param max_length: Maximum length accepted by the control., defaults to None
    :type max_length: int, optional
    :param label_ref: Opaque page-local identity of an associated field label. Reuse for equal labels, including labels kept private. Omit for nodes that do not supply a locally resolvable field., defaults to None
    :type label_ref: str, optional
    :param limited: Whether capture omitted part of this observed subtree., defaults to None
    :type limited: bool, optional
    """

    ref: str = Field(description="Unique within this page, independent of its text.")
    parent: Optional[str] = Field(
        default=None, description="Earlier enclosing node reference on this page."
    )
    kind: PageNodeKindEnum = Field(
        description="* `section` - section * `group` - group * `heading` - heading * `text` - text * `status` - status * `warning` - warning * `list` - list * `item` - item * `table` - table * `row` - row * `header` - header * `cell` - cell * `navigation` - navigation * `link` - link * `button` - button * `control` - control"
    )
    label: Optional[str] = Field(
        default=None, description="Associated control or field label."
    )
    role: Optional[str] = Field(
        default=None, description="Observed accessibility role."
    )
    accessible_name: Optional[str] = Field(
        default=None, description="Accessible name if distinct from the visible label."
    )
    headers: Optional[List[str]] = Field(
        default=None, description="Earlier header references associated with this cell."
    )
    control_type: Optional[ControlTypeEnum] = Field(
        default=None,
        description="* `input` - input * `text` - text * `textarea` - textarea * `select` - select * `checkbox` - checkbox * `radio` - radio * `number` - number * `date` - date * `time` - time * `datetime-local` - datetime-local * `email` - email * `tel` - tel * `url` - url * `search` - search * `range` - range * `color` - color * `month` - month * `week` - week * `combobox` - combobox * `switch` - switch * `contenteditable` - contenteditable * `other` - other",
    )
    editable: Optional[bool] = Field(
        default=None, description="Whether this control can be edited."
    )
    disabled: Optional[bool] = Field(
        default=None, description="Whether this control is disabled."
    )
    required: Optional[bool] = Field(
        default=None, description="Whether a value is required."
    )
    max_length: Optional[int] = Field(
        default=None, description="Maximum length accepted by the control."
    )
    label_ref: Optional[str] = Field(
        default=None,
        description="Opaque page-local identity of an associated field label. Reuse for equal labels, including labels kept private. Omit for nodes that do not supply a locally resolvable field.",
    )
    limited: Optional[bool] = Field(
        default=None,
        description="Whether capture omitted part of this observed subtree.",
    )
