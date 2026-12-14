from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .public_api_suspension_error import PublicApiSuspensionErrorData
from .api_error_detail import ApiErrorDetailData

# Union type for RunGroupsPauseCreateForbiddenResponse
# Pydantic will attempt to validate against each type in order
RunGroupsPauseCreateForbiddenResponse = Union[
    PublicApiSuspensionErrorData, ApiErrorDetailData
]
# TypeAdapter for runtime validation of RunGroupsPauseCreateForbiddenResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

RunGroupsPauseCreateForbiddenResponse_adapter = TypeAdapter(
    RunGroupsPauseCreateForbiddenResponse
)
