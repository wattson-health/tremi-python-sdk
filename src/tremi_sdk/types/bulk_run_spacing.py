from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .bulk_run_spacing_mode_enum import BulkRunSpacingModeEnum


class BulkRunSpacing(BaseModel):
    """One-time scheduling controls, interpreted before workflow input defaults.

    :param mode: * `normal` - normal * `range` - range * `interval` - interval, defaults to None
    :type mode: BulkRunSpacingModeEnum, optional
    :param start_at: Start time used by the chosen batch spacing mode., defaults to None
    :type start_at: str, optional
    :param end_at: End time of the requested scheduling range, interpreted in the supplied timezone., defaults to None
    :type end_at: str, optional
    :param interval_minutes: Minutes between scheduled rows when interval spacing is selected., defaults to None
    :type interval_minutes: float, optional
    """

    mode: Optional[BulkRunSpacingModeEnum] = Field(
        default=None,
        description="* `normal` - normal * `range` - range * `interval` - interval",
    )
    start_at: Optional[str] = Field(
        default=None, description="Start time used by the chosen batch spacing mode."
    )
    end_at: Optional[str] = Field(
        default=None,
        description="End time of the requested scheduling range, interpreted in the supplied timezone.",
    )
    interval_minutes: Optional[float] = Field(
        default=None,
        description="Minutes between scheduled rows when interval spacing is selected.",
    )
