from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .communication_design_operation_result import CommunicationDesignOperationResult
from .status_e7c_enum import StatusE7cEnum


class CommunicationDesignOperationSuccess(BaseModel):
    """CommunicationDesignOperationSuccess

    :param result: One scoped communication proposal and its native warnings.
    :type result: CommunicationDesignOperationResult
    :param request_id: Request identity supplied by the caller.
    :type request_id: str
    :param status: * `success` - success
    :type status: StatusE7cEnum
    """

    result: CommunicationDesignOperationResult = Field(
        description="One scoped communication proposal and its native warnings."
    )
    request_id: str = Field(description="Request identity supplied by the caller.")
    status: StatusE7cEnum = Field(
        default="success", description="* `success` - success"
    )
