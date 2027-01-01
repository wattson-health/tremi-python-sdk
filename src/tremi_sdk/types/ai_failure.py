from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_error import BaseError
from .utils.base_model import BaseModel


# Pydantic validation model for AiFailure
class AiFailureData(BaseModel):
    """Stable failure semantics without provider content or private diagnostics.

    :param code: Machine-readable reason. Check the endpoint's response descriptions before retrying.
    :type code: str
    :param detail: Safe explanation of the failure.
    :type detail: str
    """

    code: str = Field(
        description="Machine-readable reason. Check the endpoint's response descriptions before retrying."
    )
    detail: str = Field(description="Safe explanation of the failure.")


# Error exception class
class AiFailure(BaseError):
    """Stable failure semantics without provider content or private diagnostics.

    :param code: Machine-readable reason. Check the endpoint's response descriptions before retrying.
    :type code: str
    :param detail: Safe explanation of the failure.
    :type detail: str
    """

    _model_class = AiFailureData
