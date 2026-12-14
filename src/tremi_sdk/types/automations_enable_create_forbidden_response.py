from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .public_api_suspension_error import PublicApiSuspensionErrorData
from .api_error_detail import ApiErrorDetailData

# Union type for AutomationsEnableCreateForbiddenResponse
# Pydantic will attempt to validate against each type in order
AutomationsEnableCreateForbiddenResponse = Union[
    PublicApiSuspensionErrorData, ApiErrorDetailData
]
# TypeAdapter for runtime validation of AutomationsEnableCreateForbiddenResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AutomationsEnableCreateForbiddenResponse_adapter = TypeAdapter(
    AutomationsEnableCreateForbiddenResponse
)
