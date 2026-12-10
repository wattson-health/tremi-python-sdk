from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from .utils.base_model import BaseModel
from .draft_inbound_entry_channel_enum import DraftInboundEntryChannelEnum
from .strategy_inbound_input_schema import StrategyInboundInputSchema
from .draft_resource_reference import DraftResourceReference

# Union type for DraftInboundEntryPhoneNumberId
# Pydantic will attempt to validate against each type in order
DraftInboundEntryPhoneNumberId = Union[int, DraftResourceReference]
# TypeAdapter for runtime validation of DraftInboundEntryPhoneNumberId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftInboundEntryPhoneNumberId_adapter = TypeAdapter(DraftInboundEntryPhoneNumberId)


class DraftInboundEntry(BaseModel):
    """Keep incoming mappings and continuations while its number needs setup.

    :param phone_number_id: ID of an organization phone number eligible for this channel.
    :type phone_number_id: DraftInboundEntryPhoneNumberId
    :param channel: channel
    :type channel: DraftInboundEntryChannelEnum
    :param next_step_key: Key of the following configured step when this rule matches., defaults to None
    :type next_step_key: str, optional
    :param input_mapping: Map from automation inputs to the values read from the source event or run., defaults to None
    :type input_mapping: Dict[str, StrategyInboundInputSchema], optional
    """

    phone_number_id: DraftInboundEntryPhoneNumberId = Field(
        description="ID of an organization phone number eligible for this channel."
    )
    channel: DraftInboundEntryChannelEnum
    next_step_key: Optional[str] = Field(
        default=None,
        description="Key of the following configured step when this rule matches.",
    )
    input_mapping: Optional[Dict[str, StrategyInboundInputSchema]] = Field(
        default=None,
        description="Map from automation inputs to the values read from the source event or run.",
    )
