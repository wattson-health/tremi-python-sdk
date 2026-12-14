from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_error import BaseError
from .utils.base_model import BaseModel

PublicApiSuspensionErrorCode = typing.Union[
    typing.Literal["public_api_suspended"], typing.Any
]


# Pydantic validation model for PublicApiSuspensionError
class PublicApiSuspensionErrorData(BaseModel):
    """Describe the shared suspension body returned for a verified key.

    :param detail: Explanation of the request failure in a form suitable for display or logging.
    :type detail: str
    :param code: Identifies a valid key whose organization has suspended API access.
    :type code: PublicApiSuspensionErrorCode
    """

    detail: str = Field(
        description="Explanation of the request failure in a form suitable for display or logging."
    )
    code: PublicApiSuspensionErrorCode = Field(
        default="public_api_suspended",
        description="Identifies a valid key whose organization has suspended API access.",
    )


# Error exception class
class PublicApiSuspensionError(BaseError):
    """Describe the shared suspension body returned for a verified key.

    :param detail: Explanation of the request failure in a form suitable for display or logging.
    :type detail: str
    :param code: Identifies a valid key whose organization has suspended API access.
    :type code: PublicApiSuspensionErrorCode
    """

    _model_class = PublicApiSuspensionErrorData
