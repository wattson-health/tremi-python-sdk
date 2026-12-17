from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .public_api_suspension_error import PublicApiSuspensionErrorData
from .api_error_detail import ApiErrorDetailData

# Union type for AutomationsMetadataPartialUpdateForbiddenResponse
# Pydantic will attempt to validate against each type in order
AutomationsMetadataPartialUpdateForbiddenResponse = Union[
    PublicApiSuspensionErrorData, ApiErrorDetailData
]
# TypeAdapter for runtime validation of AutomationsMetadataPartialUpdateForbiddenResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AutomationsMetadataPartialUpdateForbiddenResponse_adapter = TypeAdapter(
    AutomationsMetadataPartialUpdateForbiddenResponse
)
