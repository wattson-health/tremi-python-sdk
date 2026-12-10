from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_error import BaseError
from .utils.base_model import BaseModel


# Pydantic validation model for StrategyConfiguredCapabilityDeploymentError
class StrategyConfiguredCapabilityDeploymentErrorData(BaseModel):
    """Safe deployment failure returned without a provider response body.

    :param detail: Explanation of the request failure in a form suitable for display or logging.
    :type detail: str
    :param errors: Validation problems that prevent this item or request from being accepted.
    :type errors: List[str]
    """

    detail: str = Field(
        description="Explanation of the request failure in a form suitable for display or logging."
    )
    errors: List[str] = Field(
        description="Validation problems that prevent this item or request from being accepted."
    )


# Error exception class
class StrategyConfiguredCapabilityDeploymentError(BaseError):
    """Safe deployment failure returned without a provider response body.

    :param detail: Explanation of the request failure in a form suitable for display or logging.
    :type detail: str
    :param errors: Validation problems that prevent this item or request from being accepted.
    :type errors: List[str]
    """

    _model_class = StrategyConfiguredCapabilityDeploymentErrorData
