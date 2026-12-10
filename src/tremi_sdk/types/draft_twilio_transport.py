from __future__ import annotations
import typing
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .draft_resource_reference import DraftResourceReference

DraftTwilioTransportProvider = typing.Union[typing.Literal["twilio"], typing.Any]

# Union type for DraftTwilioTransportConnectionId
# Pydantic will attempt to validate against each type in order
DraftTwilioTransportConnectionId = Union[str, DraftResourceReference]
# TypeAdapter for runtime validation of DraftTwilioTransportConnectionId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftTwilioTransportConnectionId_adapter = TypeAdapter(DraftTwilioTransportConnectionId)


class DraftTwilioTransport(BaseModel):
    """Retain an explicit Twilio selection while its account needs setup.

    :param provider: Integration that owns the selected app, account or component., defaults to None
    :type provider: DraftTwilioTransportProvider, optional
    :param connection_id: UUID of the saved provider connection that authorizes this operation.
    :type connection_id: DraftTwilioTransportConnectionId
    """

    provider: Optional[DraftTwilioTransportProvider] = Field(
        default=None,
        description="Integration that owns the selected app, account or component.",
    )
    connection_id: DraftTwilioTransportConnectionId = Field(
        description="UUID of the saved provider connection that authorizes this operation."
    )
