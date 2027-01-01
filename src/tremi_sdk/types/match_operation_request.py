from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .match_operation_case import MatchOperationCase


class MatchOperationRequest(BaseModel):
    """MatchOperationRequest

    :param request_id: Unique request ID. Reuse only for a retry of the identical request. Results are not retained.
    :type request_id: str
    :param contract_version: Business contract version. Omit for version two., defaults to None
    :type contract_version: int, optional
    :param case: Match selected inputs against one approved evidence scope.
    :type case: MatchOperationCase
    """

    request_id: str = Field(
        description="Unique request ID. Reuse only for a retry of the identical request. Results are not retained."
    )
    contract_version: Optional[int] = Field(
        default=None, description="Business contract version. Omit for version two."
    )
    case: MatchOperationCase = Field(
        description="Match selected inputs against one approved evidence scope."
    )
