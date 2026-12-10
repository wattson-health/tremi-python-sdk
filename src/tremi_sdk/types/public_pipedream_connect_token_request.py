from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class PublicPipedreamConnectTokenRequest(BaseModel):
    """Select an optional provider app for a new connection.

    :param app_key: Stable app identifier returned by the provider's app catalog., defaults to None
    :type app_key: str, optional
    """

    app_key: Optional[str] = Field(
        default=None,
        description="Stable app identifier returned by the provider's app catalog.",
    )
