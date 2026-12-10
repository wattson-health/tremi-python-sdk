from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class StrategyExternalEventCorrelationSchema(BaseModel):
    """Correlate a delivered external event to the correct Strategy run. Fields: run_input: Required scalar Strategy input captured on the target run. event_json_path: Restricted JSONPath locating the matching event value.

    :param run_input: Name of the frozen run input matched against the incoming event.
    :type run_input: str
    :param event_json_path: Path to the value to read from the event payload.
    :type event_json_path: str
    """

    run_input: str = Field(
        description="Name of the frozen run input matched against the incoming event."
    )
    event_json_path: str = Field(
        description="Path to the value to read from the event payload."
    )
