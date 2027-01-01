from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .discovery_result import DiscoveryResult
from .status_e7c_enum import StatusE7cEnum


class DiscoverOperationSuccess(BaseModel):
    """DiscoverOperationSuccess

    :param result: Ranked suggestions and distinct new ideas.
    :type result: DiscoveryResult
    :param request_id: Request identity supplied by the caller.
    :type request_id: str
    :param status: * `success` - success
    :type status: StatusE7cEnum
    """

    result: DiscoveryResult = Field(
        description="Ranked suggestions and distinct new ideas."
    )
    request_id: str = Field(description="Request identity supplied by the caller.")
    status: StatusE7cEnum = Field(
        default="success", description="* `success` - success"
    )
