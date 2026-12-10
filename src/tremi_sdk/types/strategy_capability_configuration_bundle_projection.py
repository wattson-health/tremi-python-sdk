from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .strategy_capability_property_bundle_projection import (
    StrategyCapabilityPropertyBundleProjection,
)


class StrategyCapabilityConfigurationBundleProjection(BaseModel):
    """StrategyCapabilityConfigurationBundleProjection

    :param component_key: Provider's stable identifier for the action or trigger component.
    :type component_key: str
    :param component_version: Exact version of the provider action or trigger definition.
    :type component_version: str
    :param configuration_state_id: Provider state token that links dependent option lookups to the configuration being edited., defaults to None
    :type configuration_state_id: str, optional
    :param count: Total number of records matching the current query before pagination.
    :type count: int
    :param results: Entries returned on this page or in the current discovery result.
    :type results: List[StrategyCapabilityPropertyBundleProjection]
    """

    component_key: str = Field(
        description="Provider's stable identifier for the action or trigger component."
    )
    component_version: str = Field(
        description="Exact version of the provider action or trigger definition."
    )
    configuration_state_id: Optional[str] = Field(
        default=None,
        description="Provider state token that links dependent option lookups to the configuration being edited.",
    )
    count: int = Field(
        description="Total number of records matching the current query before pagination."
    )
    results: List[StrategyCapabilityPropertyBundleProjection] = Field(
        description="Entries returned on this page or in the current discovery result."
    )
