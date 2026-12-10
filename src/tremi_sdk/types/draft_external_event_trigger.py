from __future__ import annotations
import typing
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from .utils.base_model import BaseModel
from .draft_resource_reference import DraftResourceReference

DraftExternalEventTriggerType = typing.Union[
    typing.Literal["external_event"], typing.Any
]

# Union type for DraftExternalEventTriggerEventId
# Pydantic will attempt to validate against each type in order
DraftExternalEventTriggerEventId = Union[str, DraftResourceReference]
# TypeAdapter for runtime validation of DraftExternalEventTriggerEventId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftExternalEventTriggerEventId_adapter = TypeAdapter(DraftExternalEventTriggerEventId)


class DraftExternalEventTrigger(BaseModel):
    """Keep event input mappings while the receiving event is being configured.

    :param type: Discriminator identifying an external event trigger., defaults to None
    :type type: DraftExternalEventTriggerType, optional
    :param event_id: UUID of the accepted event used by the action or run.
    :type event_id: DraftExternalEventTriggerEventId
    :param input_mapping: Map from automation inputs to the values read from the source event or run.
    :type input_mapping: Dict[str, str]
    """

    type: Optional[DraftExternalEventTriggerType] = Field(
        default=None, description="Discriminator identifying an external event trigger."
    )
    event_id: DraftExternalEventTriggerEventId = Field(
        description="UUID of the accepted event used by the action or run."
    )
    input_mapping: Dict[str, str] = Field(
        description="Map from automation inputs to the values read from the source event or run."
    )
