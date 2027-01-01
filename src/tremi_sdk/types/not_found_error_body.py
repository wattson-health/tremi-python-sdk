from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .ai_failure import AiFailureData
from .api_error_detail import ApiErrorDetailData

# Union type for NotFoundErrorBody
# Pydantic will attempt to validate against each type in order
NotFoundErrorBody = Union[AiFailureData, ApiErrorDetailData]
# TypeAdapter for runtime validation of NotFoundErrorBody
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

NotFoundErrorBody_adapter = TypeAdapter(NotFoundErrorBody)
