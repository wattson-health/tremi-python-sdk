from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .prepared_operation_result import PreparedOperationResult
from .status_e7c_enum import StatusE7cEnum


class PrepareOperationSuccess(BaseModel):
    """PrepareOperationSuccess

    :param result: Proposed text only, with an optional destination for later approval.
    :type result: PreparedOperationResult
    :param request_id: Request identity supplied by the caller.
    :type request_id: str
    :param status: * `success` - success
    :type status: StatusE7cEnum
    """

    result: PreparedOperationResult = Field(
        description="Proposed text only, with an optional destination for later approval."
    )
    request_id: str = Field(description="Request identity supplied by the caller.")
    status: StatusE7cEnum = Field(
        default="success", description="* `success` - success"
    )
