from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from .utils.base_error import BaseError
from .utils.base_model import BaseModel
from .api_error_detail import ApiErrorDetailData
from .public_action_execution import PublicActionExecution


class ActionsRerunCreateBadRequestResponseDetail(BaseModel):
    """ActionsRerunCreateBadRequestResponseDetail

    :param detail: Explanation of the request failure in a form suitable for display or logging.
    :type detail: str
    :param execution: Expose the canonical masked result and controls for an action execution.
    :type execution: PublicActionExecution
    """

    detail: str = Field(
        description="Explanation of the request failure in a form suitable for display or logging."
    )
    execution: PublicActionExecution = Field(
        description="Expose the canonical masked result and controls for an action execution."
    )


# Union type for ActionsRerunCreateBadRequestResponse
# Pydantic will attempt to validate against each type in order
ActionsRerunCreateBadRequestResponse = Union[
    ApiErrorDetailData,
    Dict[str, str],
    List[str],
    ActionsRerunCreateBadRequestResponseDetail,
]
# TypeAdapter for runtime validation of ActionsRerunCreateBadRequestResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ActionsRerunCreateBadRequestResponse_adapter = TypeAdapter(
    ActionsRerunCreateBadRequestResponse
)
