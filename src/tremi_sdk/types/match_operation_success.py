from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .match_operation_result import MatchOperationResult
from .status_e7c_enum import StatusE7cEnum


class MatchOperationSuccess(BaseModel):
    """MatchOperationSuccess

    :param result: Ordered matches and an optional destination.
    :type result: MatchOperationResult
    :param request_id: Request identity supplied by the caller.
    :type request_id: str
    :param status: * `success` - success
    :type status: StatusE7cEnum
    """

    result: MatchOperationResult = Field(
        description="Ordered matches and an optional destination."
    )
    request_id: str = Field(description="Request identity supplied by the caller.")
    status: StatusE7cEnum = Field(
        default="success", description="* `success` - success"
    )
