from __future__ import annotations
import typing
from typing import Any

PublicAutomationInputTypeEnum = typing.Union[
    typing.Literal[
        "string",
        "integer",
        "number",
        "boolean",
        "date",
        "datetime",
        "timezone",
        "phone_number",
        "email",
        "url",
        "enum",
        "string_list",
    ],
    typing.Any,
]
