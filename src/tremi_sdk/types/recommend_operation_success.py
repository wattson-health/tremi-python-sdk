from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .recommend_result import RecommendResult
from .status_e7c_enum import StatusE7cEnum


class RecommendOperationSuccess(BaseModel):
    """RecommendOperationSuccess

    :param result: Stable catalog order and an optional strong page-specific recommendation.
    :type result: RecommendResult
    :param request_id: Request identity supplied by the caller.
    :type request_id: str
    :param status: * `success` - success
    :type status: StatusE7cEnum
    """

    result: RecommendResult = Field(
        description="Stable catalog order and an optional strong page-specific recommendation."
    )
    request_id: str = Field(description="Request identity supplied by the caller.")
    status: StatusE7cEnum = Field(
        default="success", description="* `success` - success"
    )
