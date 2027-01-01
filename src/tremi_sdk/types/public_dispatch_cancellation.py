from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .status670enum import Status670Enum


class PublicDispatchCancellation(BaseModel):
    """Identify the cancelled persisted dispatch and its current status.

    :param dispatch_id: ID of the selected communication.
    :type dispatch_id: str
    :param status: * `scheduled` - Scheduled * `queued` - Queued * `in_progress` - In Progress * `paused` - Paused * `completed` - Completed * `failed` - Failed * `cancelled` - Cancelled * `skipped` - Skipped
    :type status: Status670Enum
    """

    dispatch_id: str = Field(description="ID of the selected communication.")
    status: Status670Enum = Field(
        description="* `scheduled` - Scheduled * `queued` - Queued * `in_progress` - In Progress * `paused` - Paused * `completed` - Completed * `failed` - Failed * `cancelled` - Cancelled * `skipped` - Skipped"
    )
