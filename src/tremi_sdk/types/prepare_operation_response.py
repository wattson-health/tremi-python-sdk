from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .prepare_operation_success import PrepareOperationSuccess
from .prepare_operation_insufficient import PrepareOperationInsufficient


# fernMode variant type for a shared-component member of PrepareOperationResponse
class PrepareOperationResponse_Success(PrepareOperationSuccess):
    pass


# fernMode variant type for a shared-component member of PrepareOperationResponse
class PrepareOperationResponse_Insufficient(PrepareOperationInsufficient):
    pass


# Union type for PrepareOperationResponse
# Pydantic will attempt to validate against each type in order
PrepareOperationResponse = Union[PrepareOperationSuccess, PrepareOperationInsufficient]
# TypeAdapter for runtime validation of PrepareOperationResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PrepareOperationResponse_adapter = TypeAdapter(PrepareOperationResponse)
