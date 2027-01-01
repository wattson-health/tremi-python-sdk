from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .ai_failure import AiFailureData
from .api_error_detail import ApiErrorDetailData

# Union type for AiOperationActionDesignNotFoundResponse
# Pydantic will attempt to validate against each type in order
AiOperationActionDesignNotFoundResponse = Union[AiFailureData, ApiErrorDetailData]
# TypeAdapter for runtime validation of AiOperationActionDesignNotFoundResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AiOperationActionDesignNotFoundResponse_adapter = TypeAdapter(
    AiOperationActionDesignNotFoundResponse
)
