from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .discover_records_result import DiscoverRecordsResult
from .status_e7c_enum import StatusE7cEnum


class DiscoverRecordsOperationSuccess(BaseModel):
    """DiscoverRecordsOperationSuccess

    :param result: Value-free discovery result bound to the supplied capture.
    :type result: DiscoverRecordsResult
    :param request_id: Request identity supplied by the caller.
    :type request_id: str
    :param status: * `success` - success
    :type status: StatusE7cEnum
    """

    result: DiscoverRecordsResult = Field(
        description="Value-free discovery result bound to the supplied capture."
    )
    request_id: str = Field(description="Request identity supplied by the caller.")
    status: StatusE7cEnum = Field(
        default="success", description="* `success` - success"
    )
