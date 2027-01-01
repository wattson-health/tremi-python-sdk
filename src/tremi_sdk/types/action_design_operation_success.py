from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .action_delta import ActionDelta
from .status_e7c_enum import StatusE7cEnum


class ActionDesignOperationSuccess(BaseModel):
    """ActionDesignOperationSuccess

    :param result: One scoped action proposal and its native warnings.
    :type result: ActionDelta
    :param request_id: Request identity supplied by the caller.
    :type request_id: str
    :param status: * `success` - success
    :type status: StatusE7cEnum
    """

    result: ActionDelta = Field(
        description="One scoped action proposal and its native warnings."
    )
    request_id: str = Field(description="Request identity supplied by the caller.")
    status: StatusE7cEnum = Field(
        default="success", description="* `success` - success"
    )
