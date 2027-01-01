from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .author_operation_success import AuthorOperationSuccess
from .author_operation_clarification import AuthorOperationClarification


# fernMode variant type for a shared-component member of AuthorOperationResponse
class AuthorOperationResponse_Success(AuthorOperationSuccess):
    pass


# fernMode variant type for a shared-component member of AuthorOperationResponse
class AuthorOperationResponse_Clarification(AuthorOperationClarification):
    pass


# Union type for AuthorOperationResponse
# Pydantic will attempt to validate against each type in order
AuthorOperationResponse = Union[AuthorOperationSuccess, AuthorOperationClarification]
# TypeAdapter for runtime validation of AuthorOperationResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AuthorOperationResponse_adapter = TypeAdapter(AuthorOperationResponse)
