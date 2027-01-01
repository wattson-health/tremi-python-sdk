from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .node_reference import NodeReference
from .discovered_binding import DiscoveredBinding


class DiscoveredRecord(BaseModel):
    """A record represented by its observed boundary and its available values.

    :param record: A portable qualified observation reference.
    :type record: NodeReference
    :param bindings: Sources present on this record. Omit the binding for a missing field.
    :type bindings: List[DiscoveredBinding]
    """

    record: NodeReference = Field(
        description="A portable qualified observation reference."
    )
    bindings: List[DiscoveredBinding] = Field(
        description="Sources present on this record. Omit the binding for a missing field."
    )
