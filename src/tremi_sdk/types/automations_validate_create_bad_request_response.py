from __future__ import annotations
from typing import Union
from typing import List
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from .api_error_detail import ApiErrorDetailData

# Union type for AutomationsValidateCreateBadRequestResponse
# Pydantic will attempt to validate against each type in order
AutomationsValidateCreateBadRequestResponse = Union[
    ApiErrorDetailData, Dict[str, str], List[str]
]
# TypeAdapter for runtime validation of AutomationsValidateCreateBadRequestResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AutomationsValidateCreateBadRequestResponse_adapter = TypeAdapter(
    AutomationsValidateCreateBadRequestResponse
)
