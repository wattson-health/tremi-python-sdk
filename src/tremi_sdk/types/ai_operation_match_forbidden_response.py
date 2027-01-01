from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .public_api_suspension_error import PublicApiSuspensionErrorData
from .ai_failure import AiFailureData
from .api_error_detail import ApiErrorDetailData

# Union type for AiOperationMatchForbiddenResponse
# Pydantic will attempt to validate against each type in order
AiOperationMatchForbiddenResponse = Union[
    PublicApiSuspensionErrorData, AiFailureData, ApiErrorDetailData
]
# TypeAdapter for runtime validation of AiOperationMatchForbiddenResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AiOperationMatchForbiddenResponse_adapter = TypeAdapter(
    AiOperationMatchForbiddenResponse
)
