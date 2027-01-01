from __future__ import annotations
import typing
from typing import Any

SelectedFieldKindEnum = typing.Union[
    typing.Literal[
        "boolean",
        "checkbox",
        "date",
        "datetime",
        "email",
        "enum",
        "input",
        "integer",
        "number",
        "phone_number",
        "select",
        "string",
        "string_list",
        "textarea",
        "timezone",
        "url",
    ],
    typing.Any,
]
