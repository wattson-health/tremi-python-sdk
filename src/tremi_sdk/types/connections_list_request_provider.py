from __future__ import annotations
import typing
from typing import Any

ConnectionsListRequestProvider = typing.Union[
    typing.Literal["autotask", "http", "pipedream", "retell", "sendgrid", "twilio"],
    typing.Any,
]
