from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .public_api_suspension_error import PublicApiSuspensionErrorData
from .ai_failure import AiFailureData
from .api_error_detail import ApiErrorDetailData

# Union type for AiOperationOutputMappingsForbiddenResponse
# Pydantic will attempt to validate against each type in order
AiOperationOutputMappingsForbiddenResponse = Union[
    PublicApiSuspensionErrorData, AiFailureData, ApiErrorDetailData
]
# TypeAdapter for runtime validation of AiOperationOutputMappingsForbiddenResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AiOperationOutputMappingsForbiddenResponse_adapter = TypeAdapter(
    AiOperationOutputMappingsForbiddenResponse
)
