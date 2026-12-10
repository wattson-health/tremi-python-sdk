from __future__ import annotations
import typing
from typing import Any

ConnectionsListRequestOrdering = typing.Union[
    typing.Literal[
        "-created_at",
        "-name",
        "-provider",
        "-status",
        "-updated_at",
        "created_at",
        "name",
        "provider",
        "status",
        "updated_at",
    ],
    typing.Any,
]
