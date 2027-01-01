from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .prepare_operation_insufficient_status_enum import (
    PrepareOperationInsufficientStatusEnum,
)


class PrepareOperationInsufficient(BaseModel):
    """PrepareOperationInsufficient

    :param request_id: Request identity supplied by the caller.
    :type request_id: str
    :param status: * `insufficient` - insufficient
    :type status: PrepareOperationInsufficientStatusEnum
    :param reason: Why the selected evidence cannot support a proposal.
    :type reason: str
    """

    request_id: str = Field(description="Request identity supplied by the caller.")
    status: PrepareOperationInsufficientStatusEnum = Field(
        default="insufficient", description="* `insufficient` - insufficient"
    )
    reason: str = Field(
        description="Why the selected evidence cannot support a proposal."
    )
