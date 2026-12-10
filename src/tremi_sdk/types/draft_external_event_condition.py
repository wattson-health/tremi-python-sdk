from __future__ import annotations
import typing
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .strategy_external_event_correlation_schema import (
    StrategyExternalEventCorrelationSchema,
)
from .draft_resource_reference import DraftResourceReference

DraftExternalEventConditionType = typing.Union[
    typing.Literal["external_event"], typing.Any
]

# Union type for DraftExternalEventConditionEventId
# Pydantic will attempt to validate against each type in order
DraftExternalEventConditionEventId = Union[str, DraftResourceReference]
# TypeAdapter for runtime validation of DraftExternalEventConditionEventId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftExternalEventConditionEventId_adapter = TypeAdapter(
    DraftExternalEventConditionEventId
)


class DraftExternalEventCondition(BaseModel):
    """Keep event correlation while its account or event still needs setup.

    :param type: Condition discriminator. Always `external_event`., defaults to None
    :type type: DraftExternalEventConditionType, optional
    :param event_id: UUID of the accepted event used by the action or run.
    :type event_id: DraftExternalEventConditionEventId
    :param correlation: Correlate a delivered external event to the correct Strategy run. Fields: run_input: Required scalar Strategy input captured on the target run. event_json_path: Restricted JSONPath locating the matching event value.
    :type correlation: StrategyExternalEventCorrelationSchema
    """

    type: Optional[DraftExternalEventConditionType] = Field(
        default=None, description="Condition discriminator. Always `external_event`."
    )
    event_id: DraftExternalEventConditionEventId = Field(
        description="UUID of the accepted event used by the action or run."
    )
    correlation: StrategyExternalEventCorrelationSchema = Field(
        description="Correlate a delivered external event to the correct Strategy run. Fields: run_input: Required scalar Strategy input captured on the target run. event_json_path: Restricted JSONPath locating the matching event value."
    )
