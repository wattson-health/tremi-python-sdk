from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .contract_version_enum import ContractVersionEnum
from .page_capture_config import PageCaptureConfig
from .ai_availability import AiAvailability


class OperationConfiguration(BaseModel):
    """Availability and capture limits for managed operation clients.

    :param contract_version: * `2` - 2
    :type contract_version: ContractVersionEnum
    :param page_capture: Deployment-owned capture and transport overrides. Omission uses built-in defaults., defaults to None
    :type page_capture: PageCaptureConfig, optional
    :param operations: Availability in product order.
    :type operations: List[AiAvailability]
    :param local_features: Client-side features that can run independently of managed inference.
    :type local_features: List[str]
    """

    contract_version: ContractVersionEnum = Field(default=2, description="* `2` - 2")
    page_capture: Optional[PageCaptureConfig] = Field(
        default=None,
        description="Deployment-owned capture and transport overrides. Omission uses built-in defaults.",
    )
    operations: List[AiAvailability] = Field(
        description="Availability in product order."
    )
    local_features: List[str] = Field(
        description="Client-side features that can run independently of managed inference."
    )
