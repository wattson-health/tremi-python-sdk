from __future__ import annotations
import typing
from typing import Any

StrategyInboundInputSchemaSourceEnum = typing.Union[
    typing.Literal[
        "contact_phone_number",
        "organization_phone_number",
        "message_body",
        "analysis_parameter",
        "literal",
    ],
    typing.Any,
]
