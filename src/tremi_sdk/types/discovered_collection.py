from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .node_reference import NodeReference
from .discovered_collection_kind_enum import DiscoveredCollectionKindEnum
from .discovered_source import DiscoveredSource
from .discovered_record import DiscoveredRecord


class DiscoveredCollection(BaseModel):
    """Ordered records sharing source identities and an observed collection boundary.

    :param collection: A portable qualified observation reference.
    :type collection: NodeReference
    :param label: Approved heading or group label when available.
    :type label: str
    :param kind: kind
    :type kind: DiscoveredCollectionKindEnum
    :param limited: Whether the collection may be incomplete due to capture omissions.
    :type limited: bool
    :param sources: Available sources in stable display order.
    :type sources: List[DiscoveredSource]
    :param records: Records in observed reading order.
    :type records: List[DiscoveredRecord]
    """

    collection: NodeReference = Field(
        description="A portable qualified observation reference."
    )
    label: Optional[str] = Field(
        description="Approved heading or group label when available."
    )
    kind: DiscoveredCollectionKindEnum
    limited: bool = Field(
        description="Whether the collection may be incomplete due to capture omissions."
    )
    sources: List[DiscoveredSource] = Field(
        description="Available sources in stable display order."
    )
    records: List[DiscoveredRecord] = Field(
        description="Records in observed reading order."
    )
