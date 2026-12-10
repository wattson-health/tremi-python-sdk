from __future__ import annotations
import typing
from typing import Any

RunsListRequestOrdering = typing.Union[
    typing.Literal["-created_at", "-updated_at", "created_at", "updated_at"], typing.Any
]
