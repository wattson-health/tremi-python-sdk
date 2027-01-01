from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .analysis_operation_success import AnalysisOperationSuccess
from .analysis_operation_clarification import AnalysisOperationClarification


# fernMode variant type for a shared-component member of AnalysisOperationResponse
class AnalysisOperationResponse_Success(AnalysisOperationSuccess):
    pass


# fernMode variant type for a shared-component member of AnalysisOperationResponse
class AnalysisOperationResponse_Clarification(AnalysisOperationClarification):
    pass


# Union type for AnalysisOperationResponse
# Pydantic will attempt to validate against each type in order
AnalysisOperationResponse = Union[
    AnalysisOperationSuccess, AnalysisOperationClarification
]
# TypeAdapter for runtime validation of AnalysisOperationResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AnalysisOperationResponse_adapter = TypeAdapter(AnalysisOperationResponse)
