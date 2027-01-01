from __future__ import annotations
import typing
from typing import Any

PageNodeKindEnum = typing.Union[
    typing.Literal[
        "section",
        "group",
        "heading",
        "text",
        "status",
        "warning",
        "list",
        "item",
        "table",
        "row",
        "header",
        "cell",
        "navigation",
        "link",
        "button",
        "control",
    ],
    typing.Any,
]
