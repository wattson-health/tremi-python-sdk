from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .communication_delivery_status_enum import CommunicationDeliveryStatusEnum


class CommunicationDelivery(BaseModel):
    """Persisted transport status for SMS and email attempts.

    :param status: * `failed` - Failed * `completed` - Completed
    :type status: CommunicationDeliveryStatusEnum
    :param failure_code: Documented numeric SMS provider failure code, when available., defaults to None
    :type failure_code: str, optional
    """

    status: CommunicationDeliveryStatusEnum = Field(
        description="* `failed` - Failed * `completed` - Completed"
    )
    failure_code: Optional[str] = Field(
        default=None,
        description="Documented numeric SMS provider failure code, when available.",
    )
