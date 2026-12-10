from __future__ import annotations
from typing import Union
from typing import List
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from .api_error_detail import ApiErrorDetailData
from .strategy_configured_capability_deployment_error import (
    StrategyConfiguredCapabilityDeploymentErrorData,
)

# Union type for ConfiguredCapabilitiesDeployCreateBadRequestResponse
# Pydantic will attempt to validate against each type in order
ConfiguredCapabilitiesDeployCreateBadRequestResponse = Union[
    ApiErrorDetailData,
    Dict[str, str],
    List[str],
    StrategyConfiguredCapabilityDeploymentErrorData,
]
# TypeAdapter for runtime validation of ConfiguredCapabilitiesDeployCreateBadRequestResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ConfiguredCapabilitiesDeployCreateBadRequestResponse_adapter = TypeAdapter(
    ConfiguredCapabilitiesDeployCreateBadRequestResponse
)
