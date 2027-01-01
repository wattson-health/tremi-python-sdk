from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .public_api_suspension_error import PublicApiSuspensionErrorData
from .ai_failure import AiFailureData
from .api_error_detail import ApiErrorDetailData

# Union type for AiOperationFindingsForbiddenResponse
# Pydantic will attempt to validate against each type in order
AiOperationFindingsForbiddenResponse = Union[
    PublicApiSuspensionErrorData, AiFailureData, ApiErrorDetailData
]
# TypeAdapter for runtime validation of AiOperationFindingsForbiddenResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AiOperationFindingsForbiddenResponse_adapter = TypeAdapter(
    AiOperationFindingsForbiddenResponse
)
