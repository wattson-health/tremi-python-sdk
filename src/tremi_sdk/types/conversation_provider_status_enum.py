from __future__ import annotations
import typing
from typing import Any

ConversationProviderStatusEnum = typing.Union[
    typing.Literal["registered", "ongoing", "ended", "error", "not_connected"],
    typing.Any,
]
