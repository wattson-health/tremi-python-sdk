from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .output_mappings_operation_case import OutputMappingsOperationCase


class OutputMappingsOperationRequest(BaseModel):
    """OutputMappingsOperationRequest

    :param request_id: Unique request ID. Reuse only for a retry of the identical request. Results are not retained.
    :type request_id: str
    :param contract_version: Business contract version. Omit for version two., defaults to None
    :type contract_version: int, optional
    :param case: Suggest compatible editable targets for the exact selected findings.
    :type case: OutputMappingsOperationCase
    """

    request_id: str = Field(
        description="Unique request ID. Reuse only for a retry of the identical request. Results are not retained."
    )
    contract_version: Optional[int] = Field(
        default=None, description="Business contract version. Omit for version two."
    )
    case: OutputMappingsOperationCase = Field(
        description="Suggest compatible editable targets for the exact selected findings."
    )
