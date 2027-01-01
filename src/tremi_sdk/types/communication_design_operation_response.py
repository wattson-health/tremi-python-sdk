from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .communication_design_operation_success import CommunicationDesignOperationSuccess
from .communication_design_operation_clarification import (
    CommunicationDesignOperationClarification,
)


# fernMode variant type for a shared-component member of CommunicationDesignOperationResponse
class CommunicationDesignOperationResponse_Success(CommunicationDesignOperationSuccess):
    pass


# fernMode variant type for a shared-component member of CommunicationDesignOperationResponse
class CommunicationDesignOperationResponse_Clarification(
    CommunicationDesignOperationClarification
):
    pass


# Union type for CommunicationDesignOperationResponse
# Pydantic will attempt to validate against each type in order
CommunicationDesignOperationResponse = Union[
    CommunicationDesignOperationSuccess, CommunicationDesignOperationClarification
]
# TypeAdapter for runtime validation of CommunicationDesignOperationResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

CommunicationDesignOperationResponse_adapter = TypeAdapter(
    CommunicationDesignOperationResponse
)
