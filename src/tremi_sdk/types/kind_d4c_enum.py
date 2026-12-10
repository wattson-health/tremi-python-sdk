from __future__ import annotations
import typing
from typing import Any

KindD4cEnum = typing.Union[
    typing.Literal[
        "connection",
        "event",
        "action",
        "phone_number",
        "email",
        "sender",
        "workflow",
        "retell_agent",
        "retell_version",
        "retell_tag",
    ],
    typing.Any,
]
