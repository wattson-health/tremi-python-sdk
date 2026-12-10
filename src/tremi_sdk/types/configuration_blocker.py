from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class ConfigurationBlocker(BaseModel):
    """Name an affected workflow and explain what must be corrected.

    :param strategy_id: UUID of the automation affected by this issue when the check identifies one.
    :type strategy_id: str
    :param strategy_name: Name of the affected automation for display alongside the issue.
    :type strategy_name: str
    :param message: Reason publication is blocked and, when available, how to resolve it.
    :type message: str
    """

    strategy_id: Optional[str] = Field(
        description="UUID of the automation affected by this issue when the check identifies one."
    )
    strategy_name: str = Field(
        description="Name of the affected automation for display alongside the issue."
    )
    message: str = Field(
        description="Reason publication is blocked and, when available, how to resolve it."
    )
