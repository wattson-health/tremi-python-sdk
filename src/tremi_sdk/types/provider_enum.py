from __future__ import annotations
import typing
from typing import Any

ProviderEnum = typing.Union[
    typing.Literal["autotask", "http", "pipedream", "retell", "sendgrid", "twilio"],
    typing.Any,
]
