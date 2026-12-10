from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel

# Union type for ResolvedSetupReferencePathItem
# Pydantic will attempt to validate against each type in order
ResolvedSetupReferencePathItem = Union[str, int]
# TypeAdapter for runtime validation of ResolvedSetupReferencePathItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ResolvedSetupReferencePathItem_adapter = TypeAdapter(ResolvedSetupReferencePathItem)


# Union type for ResolvedSetupReferenceResourceId
# Pydantic will attempt to validate against each type in order
ResolvedSetupReferenceResourceId = Union[str, int]
# TypeAdapter for runtime validation of ResolvedSetupReferenceResourceId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ResolvedSetupReferenceResourceId_adapter = TypeAdapter(ResolvedSetupReferenceResourceId)


class ResolvedSetupReference(BaseModel):
    """Associate a resolved workflow field with its still-editable setup resource. The last materialized ID guards against overwriting a manual replacement. Paths address only schema-owned resource positions, with stable action keys. These local bindings never appear in portable recipe documents.

    :param path: Path to the affected configuration field or value inside the relevant document.
    :type path: List[ResolvedSetupReferencePathItem]
    :param resource_key: Stable resource slot key used in draft references and setup bindings.
    :type resource_key: str
    :param resource_id: Identifier of the selected organization-owned setup resource.
    :type resource_id: ResolvedSetupReferenceResourceId
    """

    path: List[ResolvedSetupReferencePathItem] = Field(
        description="Path to the affected configuration field or value inside the relevant document."
    )
    resource_key: str = Field(
        description="Stable resource slot key used in draft references and setup bindings."
    )
    resource_id: ResolvedSetupReferenceResourceId = Field(
        description="Identifier of the selected organization-owned setup resource."
    )
