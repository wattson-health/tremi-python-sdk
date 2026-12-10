from __future__ import annotations
from typing import Union
from typing import List
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from .api_error_detail import ApiErrorDetailData

# Union type for CapabilitiesComponentsConfigurationBundleRetrieveBadRequestResponse
# Pydantic will attempt to validate against each type in order
CapabilitiesComponentsConfigurationBundleRetrieveBadRequestResponse = Union[
    ApiErrorDetailData, Dict[str, str], List[str]
]
# TypeAdapter for runtime validation of CapabilitiesComponentsConfigurationBundleRetrieveBadRequestResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

CapabilitiesComponentsConfigurationBundleRetrieveBadRequestResponse_adapter = (
    TypeAdapter(CapabilitiesComponentsConfigurationBundleRetrieveBadRequestResponse)
)
