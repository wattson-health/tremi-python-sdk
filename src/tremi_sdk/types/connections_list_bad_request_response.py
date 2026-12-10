from __future__ import annotations
from typing import Union
from typing import List
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from .api_error_detail import ApiErrorDetailData

# Union type for ConnectionsListBadRequestResponse
# Pydantic will attempt to validate against each type in order
ConnectionsListBadRequestResponse = Union[ApiErrorDetailData, Dict[str, str], List[str]]
# TypeAdapter for runtime validation of ConnectionsListBadRequestResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ConnectionsListBadRequestResponse_adapter = TypeAdapter(
    ConnectionsListBadRequestResponse
)
