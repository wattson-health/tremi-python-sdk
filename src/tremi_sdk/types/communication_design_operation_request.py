from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .communication_design_operation_case import CommunicationDesignOperationCase


class CommunicationDesignOperationRequest(BaseModel):
    """CommunicationDesignOperationRequest

    :param request_id: Unique request ID. Reuse only for a retry of the identical request. Results are not retained.
    :type request_id: str
    :param contract_version: Business contract version. Omit for version two., defaults to None
    :type contract_version: int, optional
    :param case: Review one new or revised communication.
    :type case: CommunicationDesignOperationCase
    """

    request_id: str = Field(
        description="Unique request ID. Reuse only for a retry of the identical request. Results are not retained."
    )
    contract_version: Optional[int] = Field(
        default=None, description="Business contract version. Omit for version two."
    )
    case: CommunicationDesignOperationCase = Field(
        description="Review one new or revised communication."
    )
