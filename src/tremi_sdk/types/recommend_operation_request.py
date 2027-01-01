from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .recommend_operation_case import RecommendOperationCase


class RecommendOperationRequest(BaseModel):
    """RecommendOperationRequest

    :param request_id: Unique request ID. Reuse only for a retry of the identical request. Results are not retained.
    :type request_id: str
    :param contract_version: Business contract version. Omit for version two., defaults to None
    :type contract_version: int, optional
    :param case: Rank enabled published automations using page structure and confirmed relationships.
    :type case: RecommendOperationCase
    """

    request_id: str = Field(
        description="Unique request ID. Reuse only for a retry of the identical request. Results are not retained."
    )
    contract_version: Optional[int] = Field(
        default=None, description="Business contract version. Omit for version two."
    )
    case: RecommendOperationCase = Field(
        description="Rank enabled published automations using page structure and confirmed relationships."
    )
