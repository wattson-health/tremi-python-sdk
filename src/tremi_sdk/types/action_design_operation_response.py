from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .action_design_operation_success import ActionDesignOperationSuccess
from .action_design_operation_clarification import ActionDesignOperationClarification


# fernMode variant type for a shared-component member of ActionDesignOperationResponse
class ActionDesignOperationResponse_Success(ActionDesignOperationSuccess):
    pass


# fernMode variant type for a shared-component member of ActionDesignOperationResponse
class ActionDesignOperationResponse_Clarification(ActionDesignOperationClarification):
    pass


# Union type for ActionDesignOperationResponse
# Pydantic will attempt to validate against each type in order
ActionDesignOperationResponse = Union[
    ActionDesignOperationSuccess, ActionDesignOperationClarification
]
# TypeAdapter for runtime validation of ActionDesignOperationResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ActionDesignOperationResponse_adapter = TypeAdapter(ActionDesignOperationResponse)
