from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .analysis_operation_result import AnalysisOperationResult
from .status_e7c_enum import StatusE7cEnum


class AnalysisOperationSuccess(BaseModel):
    """AnalysisOperationSuccess

    :param result: A supported answer and the selected evidence used.
    :type result: AnalysisOperationResult
    :param request_id: Request identity supplied by the caller.
    :type request_id: str
    :param status: * `success` - success
    :type status: StatusE7cEnum
    """

    result: AnalysisOperationResult = Field(
        description="A supported answer and the selected evidence used."
    )
    request_id: str = Field(description="Request identity supplied by the caller.")
    status: StatusE7cEnum = Field(
        default="success", description="* `success` - success"
    )
