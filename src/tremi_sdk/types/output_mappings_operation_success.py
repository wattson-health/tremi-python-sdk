from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .output_mappings_operation_result import OutputMappingsOperationResult
from .status_e7c_enum import StatusE7cEnum


class OutputMappingsOperationSuccess(BaseModel):
    """OutputMappingsOperationSuccess

    :param result: One-to-one reviewable associations without finding values.
    :type result: OutputMappingsOperationResult
    :param request_id: Request identity supplied by the caller.
    :type request_id: str
    :param status: * `success` - success
    :type status: StatusE7cEnum
    """

    result: OutputMappingsOperationResult = Field(
        description="One-to-one reviewable associations without finding values."
    )
    request_id: str = Field(description="Request identity supplied by the caller.")
    status: StatusE7cEnum = Field(
        default="success", description="* `success` - success"
    )
