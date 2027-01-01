from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .page_node_kind_enum import PageNodeKindEnum
from .control_type_enum import ControlTypeEnum
from .page_choice import PageChoice

# Union type for PageNodeValue
# Pydantic will attempt to validate against each type in order
PageNodeValue = Union[str, float, bool]
# TypeAdapter for runtime validation of PageNodeValue
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PageNodeValue_adapter = TypeAdapter(PageNodeValue)


# Union type for PageNodeMinimum
# Pydantic will attempt to validate against each type in order
PageNodeMinimum = Union[str, float, bool]
# TypeAdapter for runtime validation of PageNodeMinimum
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PageNodeMinimum_adapter = TypeAdapter(PageNodeMinimum)


# Union type for PageNodeMaximum
# Pydantic will attempt to validate against each type in order
PageNodeMaximum = Union[str, float, bool]
# TypeAdapter for runtime validation of PageNodeMaximum
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PageNodeMaximum_adapter = TypeAdapter(PageNodeMaximum)


# Union type for PageNodeStep
# Pydantic will attempt to validate against each type in order
PageNodeStep = Union[str, float, bool]
# TypeAdapter for runtime validation of PageNodeStep
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PageNodeStep_adapter = TypeAdapter(PageNodeStep)


class PageNode(BaseModel):
    """One observation in reading order. Omit unknown properties.

    :param ref: Unique within this page, independent of its text.
    :type ref: str
    :param parent: Earlier enclosing node reference on this page., defaults to None
    :type parent: str, optional
    :param kind: * `section` - section * `group` - group * `heading` - heading * `text` - text * `status` - status * `warning` - warning * `list` - list * `item` - item * `table` - table * `row` - row * `header` - header * `cell` - cell * `navigation` - navigation * `link` - link * `button` - button * `control` - control
    :type kind: PageNodeKindEnum
    :param text: Rendered text at this node, excluding separately represented descendants., defaults to None
    :type text: str, optional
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
    :param value: Observed current value. Omission means unknown, empty text means blank., defaults to None
    :type value: PageNodeValue, optional
    :param choices: Available options in display order., defaults to None
    :type choices: List[PageChoice], optional
    :param editable: Whether this control can be edited., defaults to None
    :type editable: bool, optional
    :param disabled: Whether this control is disabled., defaults to None
    :type disabled: bool, optional
    :param required: Whether a value is required., defaults to None
    :type required: bool, optional
    :param minimum: Observed lower bound., defaults to None
    :type minimum: PageNodeMinimum, optional
    :param maximum: Observed upper bound., defaults to None
    :type maximum: PageNodeMaximum, optional
    :param step: Observed increment., defaults to None
    :type step: PageNodeStep, optional
    :param max_length: Maximum length accepted by the control., defaults to None
    :type max_length: int, optional
    :param selected: Whether this element is selected., defaults to None
    :type selected: bool, optional
    """

    ref: str = Field(description="Unique within this page, independent of its text.")
    parent: Optional[str] = Field(
        default=None, description="Earlier enclosing node reference on this page."
    )
    kind: PageNodeKindEnum = Field(
        description="* `section` - section * `group` - group * `heading` - heading * `text` - text * `status` - status * `warning` - warning * `list` - list * `item` - item * `table` - table * `row` - row * `header` - header * `cell` - cell * `navigation` - navigation * `link` - link * `button` - button * `control` - control"
    )
    text: Optional[str] = Field(
        default=None,
        description="Rendered text at this node, excluding separately represented descendants.",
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
    value: Optional[PageNodeValue] = Field(
        default=None,
        description="Observed current value. Omission means unknown, empty text means blank.",
    )
    choices: Optional[List[PageChoice]] = Field(
        default=None, description="Available options in display order."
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
    minimum: Optional[PageNodeMinimum] = Field(
        default=None, description="Observed lower bound."
    )
    maximum: Optional[PageNodeMaximum] = Field(
        default=None, description="Observed upper bound."
    )
    step: Optional[PageNodeStep] = Field(
        default=None, description="Observed increment."
    )
    max_length: Optional[int] = Field(
        default=None, description="Maximum length accepted by the control."
    )
    selected: Optional[bool] = Field(
        default=None, description="Whether this element is selected."
    )
