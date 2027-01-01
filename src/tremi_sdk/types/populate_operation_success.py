from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .populate_result import PopulateResult
from .status_e7c_enum import StatusE7cEnum


class PopulateOperationSuccess(BaseModel):
    """PopulateOperationSuccess

    :param result: Compact collection associations or per-row form offers, without record values.
    :type result: PopulateResult
    :param request_id: Request identity supplied by the caller.
    :type request_id: str
    :param status: * `success` - success
    :type status: StatusE7cEnum
    """

    result: PopulateResult = Field(
        description="Compact collection associations or per-row form offers, without record values."
    )
    request_id: str = Field(description="Request identity supplied by the caller.")
    status: StatusE7cEnum = Field(
        default="success", description="* `success` - success"
    )
