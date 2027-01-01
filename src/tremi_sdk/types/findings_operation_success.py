from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .findings_result import FindingsResult
from .status_e7c_enum import StatusE7cEnum


class FindingsOperationSuccess(BaseModel):
    """FindingsOperationSuccess

    :param result: Additional findings only, in suggested order.
    :type result: FindingsResult
    :param request_id: Request identity supplied by the caller.
    :type request_id: str
    :param status: * `success` - success
    :type status: StatusE7cEnum
    """

    result: FindingsResult = Field(
        description="Additional findings only, in suggested order."
    )
    request_id: str = Field(description="Request identity supplied by the caller.")
    status: StatusE7cEnum = Field(
        default="success", description="* `success` - success"
    )
