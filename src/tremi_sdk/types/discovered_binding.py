from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .node_reference import NodeReference


class DiscoveredBinding(BaseModel):
    """The exact captured observation supplying a source for this record.

    :param source_id: Source identity in the owning collection.
    :type source_id: str
    :param node: A portable qualified observation reference.
    :type node: NodeReference
    """

    source_id: str = Field(description="Source identity in the owning collection.")
    node: NodeReference = Field(
        description="A portable qualified observation reference."
    )
