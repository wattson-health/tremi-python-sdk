from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_error import BaseError
from .utils.base_model import BaseModel
from .public_action_execution import PublicActionExecution


# Pydantic validation model for ActionsRerunCreateServiceUnavailableResponse
class ActionsRerunCreateServiceUnavailableResponseData(BaseModel):
    """ActionsRerunCreateServiceUnavailableResponse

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


# Error exception class
class ActionsRerunCreateServiceUnavailableResponse(BaseError):
    """ActionsRerunCreateServiceUnavailableResponse

    :param detail: Explanation of the request failure in a form suitable for display or logging.
    :type detail: str
    :param execution: Expose the canonical masked result and controls for an action execution.
    :type execution: PublicActionExecution
    """

    _model_class = ActionsRerunCreateServiceUnavailableResponseData
