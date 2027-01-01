from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .author_operation_result import AuthorOperationResult
from .status_e7c_enum import StatusE7cEnum


class AuthorOperationSuccess(BaseModel):
    """AuthorOperationSuccess

    :param result: Normalized native draft ready for explicit review.
    :type result: AuthorOperationResult
    :param request_id: Request identity supplied by the caller.
    :type request_id: str
    :param status: * `success` - success
    :type status: StatusE7cEnum
    """

    result: AuthorOperationResult = Field(
        description="Normalized native draft ready for explicit review."
    )
    request_id: str = Field(description="Request identity supplied by the caller.")
    status: StatusE7cEnum = Field(
        default="success", description="* `success` - success"
    )
