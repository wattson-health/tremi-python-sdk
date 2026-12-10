from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_error import BaseError
from .utils.base_model import BaseModel


# Pydantic validation model for ApiErrorDetail
class ApiErrorDetailData(BaseModel):
    """Describe errors rendered as a JSON object with a human-readable detail.

    :param detail: A human-readable explanation of why the request failed.
    :type detail: str
    """

    detail: str = Field(
        description="A human-readable explanation of why the request failed."
    )


# Error exception class
class ApiErrorDetail(BaseError):
    """Describe errors rendered as a JSON object with a human-readable detail.

    :param detail: A human-readable explanation of why the request failed.
    :type detail: str
    """

    _model_class = ApiErrorDetailData
