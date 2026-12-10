from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .draft_resource_reference import DraftResourceReference
from .strategy_wattson_message_transport_schema import (
    StrategyWattsonMessageTransportSchema,
)
from .draft_twilio_transport import DraftTwilioTransport

# Union type for DraftSendersCallPhoneNumberId
# Pydantic will attempt to validate against each type in order
DraftSendersCallPhoneNumberId = Union[int, DraftResourceReference]
# TypeAdapter for runtime validation of DraftSendersCallPhoneNumberId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftSendersCallPhoneNumberId_adapter = TypeAdapter(DraftSendersCallPhoneNumberId)


# Union type for DraftSendersMessagePhoneNumberId
# Pydantic will attempt to validate against each type in order
DraftSendersMessagePhoneNumberId = Union[int, DraftResourceReference]
# TypeAdapter for runtime validation of DraftSendersMessagePhoneNumberId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftSendersMessagePhoneNumberId_adapter = TypeAdapter(DraftSendersMessagePhoneNumberId)


# fernMode variant type for a shared-component member of DraftSendersMessageTransport
class DraftSendersMessageTransport_Wattson(StrategyWattsonMessageTransportSchema):
    pass


# fernMode variant type for a shared-component member of DraftSendersMessageTransport
class DraftSendersMessageTransport_Twilio(DraftTwilioTransport):
    pass


# Union type for DraftSendersMessageTransport
# Pydantic will attempt to validate against each type in order
DraftSendersMessageTransport = Union[
    StrategyWattsonMessageTransportSchema, DraftTwilioTransport
]
# TypeAdapter for runtime validation of DraftSendersMessageTransport
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftSendersMessageTransport_adapter = TypeAdapter(DraftSendersMessageTransport)


# Union type for DraftSendersChatPhoneNumberId
# Pydantic will attempt to validate against each type in order
DraftSendersChatPhoneNumberId = Union[int, DraftResourceReference]
# TypeAdapter for runtime validation of DraftSendersChatPhoneNumberId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftSendersChatPhoneNumberId_adapter = TypeAdapter(DraftSendersChatPhoneNumberId)


# Union type for DraftSendersEmailId
# Pydantic will attempt to validate against each type in order
DraftSendersEmailId = Union[str, DraftResourceReference]
# TypeAdapter for runtime validation of DraftSendersEmailId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftSendersEmailId_adapter = TypeAdapter(DraftSendersEmailId)


class DraftSenders(BaseModel):
    """Allow unfinished sender selections without falling back to another account.

    :param call_phone_number_id: ID of the phone number used for voice calls., defaults to None
    :type call_phone_number_id: DraftSendersCallPhoneNumberId, optional
    :param message_phone_number_id: ID of the phone number used to send SMS., defaults to None
    :type message_phone_number_id: DraftSendersMessagePhoneNumberId, optional
    :param message_transport: Provider and channel settings used to send SMS., defaults to None
    :type message_transport: DraftSendersMessageTransport, optional
    :param chat_phone_number_id: ID of the phone number available for AI text conversations., defaults to None
    :type chat_phone_number_id: DraftSendersChatPhoneNumberId, optional
    :param email_id: ID of the verified email address selected for sending., defaults to None
    :type email_id: DraftSendersEmailId, optional
    """

    call_phone_number_id: Optional[DraftSendersCallPhoneNumberId] = Field(
        default=None, description="ID of the phone number used for voice calls."
    )
    message_phone_number_id: Optional[DraftSendersMessagePhoneNumberId] = Field(
        default=None, description="ID of the phone number used to send SMS."
    )
    message_transport: Optional[DraftSendersMessageTransport] = Field(
        default=None, description="Provider and channel settings used to send SMS."
    )
    chat_phone_number_id: Optional[DraftSendersChatPhoneNumberId] = Field(
        default=None,
        description="ID of the phone number available for AI text conversations.",
    )
    email_id: Optional[DraftSendersEmailId] = Field(
        default=None,
        description="ID of the verified email address selected for sending.",
    )
