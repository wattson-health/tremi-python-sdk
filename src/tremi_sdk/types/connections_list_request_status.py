from __future__ import annotations
import typing
from typing import Any

ConnectionsListRequestStatus = typing.Union[
    typing.Literal["active", "archived", "disabled", "error", "pending"], typing.Any
]
