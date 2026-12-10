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
from .existing_resource_choice import ExistingResourceChoice
from .create_resource_choice import CreateResourceChoice
from .later_resource_choice import LaterResourceChoice
from .error_code_enum import ErrorCodeEnum

# Union type for DraftSetupResourceProvider
# Pydantic will attempt to validate against each type in order
DraftSetupResourceProvider = Union[str, str]
# TypeAdapter for runtime validation of DraftSetupResourceProvider
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftSetupResourceProvider_adapter = TypeAdapter(DraftSetupResourceProvider)


# Union type for DraftSetupResourceChannel
# Pydantic will attempt to validate against each type in order
DraftSetupResourceChannel = Union[str, str]
# TypeAdapter for runtime validation of DraftSetupResourceChannel
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftSetupResourceChannel_adapter = TypeAdapter(DraftSetupResourceChannel)


# fernMode variant type for a shared-component member of DraftSetupResourceChoice
class DraftSetupResourceChoice_Existing(ExistingResourceChoice):
    pass


# fernMode variant type for a shared-component member of DraftSetupResourceChoice
class DraftSetupResourceChoice_Create(CreateResourceChoice):
    pass


# fernMode variant type for a shared-component member of DraftSetupResourceChoice
class DraftSetupResourceChoice_Later(LaterResourceChoice):
    pass


# Union type for DraftSetupResourceChoice
# Pydantic will attempt to validate against each type in order
DraftSetupResourceChoice = Union[
    ExistingResourceChoice, CreateResourceChoice, LaterResourceChoice
]
# TypeAdapter for runtime validation of DraftSetupResourceChoice
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftSetupResourceChoice_adapter = TypeAdapter(DraftSetupResourceChoice)


# Union type for DraftSetupResourceErrorCode
# Pydantic will attempt to validate against each type in order
DraftSetupResourceErrorCode = Union[str, str]
# TypeAdapter for runtime validation of DraftSetupResourceErrorCode
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftSetupResourceErrorCode_adapter = TypeAdapter(DraftSetupResourceErrorCode)


class DraftSetupResource(BaseModel):
    """An independent workflow-local definition and its receiving-org choice.

    :param key: Stable machine-readable key referenced by related configuration or lookups.
    :type key: str
    :param label: Human-readable name shown beside this resource or choice.
    :type label: str
    :param kind: kind
    :type kind: KindD4cEnum
    :param provider: Integration that owns the selected app, account or component., defaults to None
    :type provider: DraftSetupResourceProvider, optional
    :param external_app_key: Identifier of the provider app or integration associated with the connection., defaults to None
    :type external_app_key: str, optional
    :param component_key: Provider's stable identifier for the action or trigger component., defaults to None
    :type component_key: str, optional
    :param channel: Transport used for the communication, such as voice, AI text, SMS or email., defaults to None
    :type channel: DraftSetupResourceChannel, optional
    :param connection_slot: Key of the setup slot supplying the account for this dependent resource., defaults to None
    :type connection_slot: str, optional
    :param agent_slot: Setup slot whose selected Retell agent supplies compatible versions or tags., defaults to None
    :type agent_slot: str, optional
    :param help_text: User-facing guidance shown beside the relevant configuration control., defaults to None
    :type help_text: str, optional
    :param definition: Field or resource definition used to validate the value and render its available choices., defaults to None
    :type definition: RecipeCapabilityDefinition, optional
    :param choice: Selected option from the configured set of valid values., defaults to None
    :type choice: DraftSetupResourceChoice, optional
    :param error_code: Machine-readable classification of the operation's latest error, when available., defaults to None
    :type error_code: DraftSetupResourceErrorCode, optional
    """

    key: str = Field(
        description="Stable machine-readable key referenced by related configuration or lookups."
    )
    label: str = Field(
        description="Human-readable name shown beside this resource or choice."
    )
    kind: KindD4cEnum
    provider: Optional[DraftSetupResourceProvider] = Field(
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
    channel: Optional[DraftSetupResourceChannel] = Field(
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
    choice: Optional[DraftSetupResourceChoice] = Field(
        default=None,
        description="Selected option from the configured set of valid values.",
    )
    error_code: Optional[DraftSetupResourceErrorCode] = Field(
        default=None,
        description="Machine-readable classification of the operation's latest error, when available.",
    )
