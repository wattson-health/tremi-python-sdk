from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .kind_d4c_enum import KindD4cEnum
from .recipe_capability_definition import RecipeCapabilityDefinition
from .provider345enum import Provider345Enum
from .blank_enum import BlankEnum
from .channel1f2enum import Channel1f2Enum

# Union type for RecipeSlotProvider
# Pydantic will attempt to validate against each type in order
RecipeSlotProvider = Union[str, str]
# TypeAdapter for runtime validation of RecipeSlotProvider
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

RecipeSlotProvider_adapter = TypeAdapter(RecipeSlotProvider)


# Union type for RecipeSlotChannel
# Pydantic will attempt to validate against each type in order
RecipeSlotChannel = Union[str, str]
# TypeAdapter for runtime validation of RecipeSlotChannel
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

RecipeSlotChannel_adapter = TypeAdapter(RecipeSlotChannel)


class RecipeSlot(BaseModel):
    """A named resource selection supplied by each receiving organization. connection_slot links provider-owned resources to another selected slot. Component identity restricts event/action choices without copying credentials.

    :param key: Stable machine-readable key referenced by related configuration or lookups.
    :type key: str
    :param label: Human-readable name shown beside this resource or choice.
    :type label: str
    :param kind: kind
    :type kind: KindD4cEnum
    :param provider: Integration that owns the selected app, account or component., defaults to None
    :type provider: RecipeSlotProvider, optional
    :param external_app_key: Identifier of the provider app or integration associated with the connection., defaults to None
    :type external_app_key: str, optional
    :param component_key: Provider's stable identifier for the action or trigger component., defaults to None
    :type component_key: str, optional
    :param channel: Transport used for the communication, such as voice, AI text, SMS or email., defaults to None
    :type channel: RecipeSlotChannel, optional
    :param connection_slot: Key of the setup slot supplying the account for this dependent resource., defaults to None
    :type connection_slot: str, optional
    :param agent_slot: Setup slot whose selected Retell agent supplies compatible versions or tags., defaults to None
    :type agent_slot: str, optional
    :param help_text: User-facing guidance shown beside the relevant configuration control., defaults to None
    :type help_text: str, optional
    :param definition: Field or resource definition used to validate the value and render its available choices., defaults to None
    :type definition: RecipeCapabilityDefinition, optional
    """

    key: str = Field(
        description="Stable machine-readable key referenced by related configuration or lookups."
    )
    label: str = Field(
        description="Human-readable name shown beside this resource or choice."
    )
    kind: KindD4cEnum
    provider: Optional[RecipeSlotProvider] = Field(
        default=None,
        description="Integration that owns the selected app, account or component.",
    )
    external_app_key: Optional[str] = Field(
        default=None,
        description="Identifier of the provider app or integration associated with the connection.",
    )
    component_key: Optional[str] = Field(
        default=None,
        description="Provider's stable identifier for the action or trigger component.",
    )
    channel: Optional[RecipeSlotChannel] = Field(
        default=None,
        description="Transport used for the communication, such as voice, AI text, SMS or email.",
    )
    connection_slot: Optional[str] = Field(
        default=None,
        description="Key of the setup slot supplying the account for this dependent resource.",
    )
    agent_slot: Optional[str] = Field(
        default=None,
        description="Setup slot whose selected Retell agent supplies compatible versions or tags.",
    )
    help_text: Optional[str] = Field(
        default=None,
        description="User-facing guidance shown beside the relevant configuration control.",
    )
    definition: Optional[RecipeCapabilityDefinition] = Field(
        default=None,
        description="Field or resource definition used to validate the value and render its available choices.",
    )
