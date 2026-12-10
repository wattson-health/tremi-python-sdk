from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel
from .strategy_analysis_field_setting_schema import StrategyAnalysisFieldSettingSchema


class StrategyAnalysisFieldSettingsSchema(BaseModel):
    """Channel-scoped labels survive agent changes and are frozen with each run.

    :param call: Configuration used when the automation places or receives a phone call., defaults to None
    :type call: Dict[str, StrategyAnalysisFieldSettingSchema], optional
    :param chat: Configuration used for an AI text conversation., defaults to None
    :type chat: Dict[str, StrategyAnalysisFieldSettingSchema], optional
    """

    call: Optional[Dict[str, StrategyAnalysisFieldSettingSchema]] = Field(
        default=None,
        description="Configuration used when the automation places or receives a phone call.",
    )
    chat: Optional[Dict[str, StrategyAnalysisFieldSettingSchema]] = Field(
        default=None, description="Configuration used for an AI text conversation."
    )
