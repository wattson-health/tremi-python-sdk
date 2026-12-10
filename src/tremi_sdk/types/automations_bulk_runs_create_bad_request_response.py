from __future__ import annotations
from typing import Union
from typing import List
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from .api_error_detail import ApiErrorDetailData
from .public_bulk_run_preview import PublicBulkRunPreview

# Union type for AutomationsBulkRunsCreateBadRequestResponse
# Pydantic will attempt to validate against each type in order
AutomationsBulkRunsCreateBadRequestResponse = Union[
    ApiErrorDetailData, Dict[str, str], List[str], PublicBulkRunPreview
]
# TypeAdapter for runtime validation of AutomationsBulkRunsCreateBadRequestResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AutomationsBulkRunsCreateBadRequestResponse_adapter = TypeAdapter(
    AutomationsBulkRunsCreateBadRequestResponse
)
