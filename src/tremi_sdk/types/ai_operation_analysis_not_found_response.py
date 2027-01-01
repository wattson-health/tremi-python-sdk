from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .ai_failure import AiFailureData
from .api_error_detail import ApiErrorDetailData

# Union type for AiOperationAnalysisNotFoundResponse
# Pydantic will attempt to validate against each type in order
AiOperationAnalysisNotFoundResponse = Union[AiFailureData, ApiErrorDetailData]
# TypeAdapter for runtime validation of AiOperationAnalysisNotFoundResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AiOperationAnalysisNotFoundResponse_adapter = TypeAdapter(
    AiOperationAnalysisNotFoundResponse
)
