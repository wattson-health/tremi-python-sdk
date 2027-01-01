from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .action_design_operation_case import ActionDesignOperationCase


class ActionDesignOperationRequest(BaseModel):
    """ActionDesignOperationRequest

    :param request_id: Unique request ID. Reuse only for a retry of the identical request. Results are not retained.
    :type request_id: str
    :param contract_version: Business contract version. Omit for version two., defaults to None
    :type contract_version: int, optional
    :param case: Propose an edit to one completion action within the current draft.
    :type case: ActionDesignOperationCase
    """

    request_id: str = Field(
        description="Unique request ID. Reuse only for a retry of the identical request. Results are not retained."
    )
    contract_version: Optional[int] = Field(
        default=None, description="Business contract version. Omit for version two."
    )
    case: ActionDesignOperationCase = Field(
        description="Propose an edit to one completion action within the current draft."
    )
