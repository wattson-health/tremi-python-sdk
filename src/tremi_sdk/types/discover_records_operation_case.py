from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .discover_records_operation_case_trigger_enum import (
    DiscoverRecordsOperationCaseTriggerEnum,
)
from .record_discovery_page_context import RecordDiscoveryPageContext


class DiscoverRecordsOperationCase(BaseModel):
    """Run discovery after the user expressly requests a read of page records.

    :param trigger: * `explicit` - explicit
    :type trigger: DiscoverRecordsOperationCaseTriggerEnum
    :param page_context: Capture graphs available to record discovery.
    :type page_context: RecordDiscoveryPageContext
    """

    trigger: DiscoverRecordsOperationCaseTriggerEnum = Field(
        default="explicit", description="* `explicit` - explicit"
    )
    page_context: RecordDiscoveryPageContext = Field(
        description="Capture graphs available to record discovery."
    )
