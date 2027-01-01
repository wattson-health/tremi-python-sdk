from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .ai_failure import AiFailureData
from .api_error_detail import ApiErrorDetailData

# Union type for AiOperationRecommendNotFoundResponse
# Pydantic will attempt to validate against each type in order
AiOperationRecommendNotFoundResponse = Union[AiFailureData, ApiErrorDetailData]
# TypeAdapter for runtime validation of AiOperationRecommendNotFoundResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AiOperationRecommendNotFoundResponse_adapter = TypeAdapter(
    AiOperationRecommendNotFoundResponse
)
