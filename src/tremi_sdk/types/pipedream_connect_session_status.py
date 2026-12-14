from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .pipedream_connect_session_status_status_enum import (
    PipedreamConnectSessionStatusStatusEnum,
)
from .public_connection import PublicConnection


class PipedreamConnectSessionStatus(BaseModel):
    """Report a hosted sign-in's progress and its authorized connection.

    :param status: * `pending` - pending * `connected` - connected
    :type status: PipedreamConnectSessionStatusStatusEnum
    :param connection: ID or summary of the organization account used for this capability.
    :type connection: PublicConnection
    """

    status: PipedreamConnectSessionStatusStatusEnum = Field(
        description="* `pending` - pending * `connected` - connected"
    )
    connection: PublicConnection | None = Field(
        description="ID or summary of the organization account used for this capability."
    )
