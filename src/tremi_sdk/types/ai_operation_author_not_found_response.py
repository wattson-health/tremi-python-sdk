from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .ai_failure import AiFailureData
from .api_error_detail import ApiErrorDetailData

# Union type for AiOperationAuthorNotFoundResponse
# Pydantic will attempt to validate against each type in order
AiOperationAuthorNotFoundResponse = Union[AiFailureData, ApiErrorDetailData]
# TypeAdapter for runtime validation of AiOperationAuthorNotFoundResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AiOperationAuthorNotFoundResponse_adapter = TypeAdapter(
    AiOperationAuthorNotFoundResponse
)
