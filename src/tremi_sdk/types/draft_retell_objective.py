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

DraftRetellObjectiveType = typing.Union[typing.Literal["retell_agent"], typing.Any]

# Union type for DraftRetellObjectiveConnectionId
# Pydantic will attempt to validate against each type in order
DraftRetellObjectiveConnectionId = Union[str, DraftResourceReference]
# TypeAdapter for runtime validation of DraftRetellObjectiveConnectionId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftRetellObjectiveConnectionId_adapter = TypeAdapter(DraftRetellObjectiveConnectionId)


# Union type for DraftRetellObjectiveAgentId
# Pydantic will attempt to validate against each type in order
DraftRetellObjectiveAgentId = Union[str, DraftResourceReference]
# TypeAdapter for runtime validation of DraftRetellObjectiveAgentId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftRetellObjectiveAgentId_adapter = TypeAdapter(DraftRetellObjectiveAgentId)


# Union type for DraftRetellObjectiveAgentVersion
# Pydantic will attempt to validate against each type in order
DraftRetellObjectiveAgentVersion = Union[int, DraftResourceReference]
# TypeAdapter for runtime validation of DraftRetellObjectiveAgentVersion
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftRetellObjectiveAgentVersion_adapter = TypeAdapter(DraftRetellObjectiveAgentVersion)


# Union type for DraftRetellObjectiveAgentTag
# Pydantic will attempt to validate against each type in order
DraftRetellObjectiveAgentTag = Union[str, DraftResourceReference]
# TypeAdapter for runtime validation of DraftRetellObjectiveAgentTag
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftRetellObjectiveAgentTag_adapter = TypeAdapter(DraftRetellObjectiveAgentTag)


class DraftRetellObjective(BaseModel):
    """Retain customer-owned agent selections that have not been resolved yet.

    :param type: Discriminator identifying a bring-your-own Retell agent., defaults to None
    :type type: DraftRetellObjectiveType, optional
    :param connection_id: UUID of the saved provider connection that authorizes this operation.
    :type connection_id: DraftRetellObjectiveConnectionId
    :param agent_id: Provider identifier for the Retell agent that will handle the selected channel.
    :type agent_id: DraftRetellObjectiveAgentId
    :param agent_version: Numbered Retell agent version, when an explicit version is selected or recorded., defaults to None
    :type agent_version: DraftRetellObjectiveAgentVersion, optional
    :param agent_tag: Retell agent release tag to use when resolving a deployed version., defaults to None
    :type agent_tag: DraftRetellObjectiveAgentTag, optional
    """

    type: Optional[DraftRetellObjectiveType] = Field(
        default=None,
        description="Discriminator identifying a bring-your-own Retell agent.",
    )
    connection_id: DraftRetellObjectiveConnectionId = Field(
        description="UUID of the saved provider connection that authorizes this operation."
    )
    agent_id: DraftRetellObjectiveAgentId = Field(
        description="Provider identifier for the Retell agent that will handle the selected channel."
    )
    agent_version: Optional[DraftRetellObjectiveAgentVersion] = Field(
        default=None,
        description="Numbered Retell agent version, when an explicit version is selected or recorded.",
    )
    agent_tag: Optional[DraftRetellObjectiveAgentTag] = Field(
        default=None,
        description="Retell agent release tag to use when resolving a deployed version.",
    )
