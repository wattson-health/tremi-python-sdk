from __future__ import annotations
import typing
from typing import Any

ControlTypeEnum = typing.Union[
    typing.Literal[
        "input",
        "text",
        "textarea",
        "select",
        "checkbox",
        "radio",
        "number",
        "date",
        "time",
        "datetime-local",
        "email",
        "tel",
        "url",
        "search",
        "range",
        "color",
        "month",
        "week",
        "combobox",
        "switch",
        "contenteditable",
        "other",
    ],
    typing.Any,
]
