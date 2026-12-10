from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class StrategyCapabilityOptionProjection(BaseModel):
    """StrategyCapabilityOptionProjection

    :param value: Value supplied for this field, interpreted according to its declared type.
    :type value: Any
    :param label: Human-readable name shown beside this resource or choice.
    :type label: str
    :param description: Human-readable explanation displayed with this resource in the catalog or dashboard., defaults to None
    :type description: str, optional
    """

    value: Any = Field(
        description="Value supplied for this field, interpreted according to its declared type."
    )
    label: str = Field(
        description="Human-readable name shown beside this resource or choice."
    )
    description: Optional[str] = Field(
        default=None,
        description="Human-readable explanation displayed with this resource in the catalog or dashboard.",
    )
