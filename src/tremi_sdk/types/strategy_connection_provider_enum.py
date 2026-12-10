from __future__ import annotations
import typing
from typing import Any

StrategyConnectionProviderEnum = typing.Union[
    typing.Literal["autotask", "http", "pipedream", "retell", "sendgrid", "twilio"],
    typing.Any,
]
