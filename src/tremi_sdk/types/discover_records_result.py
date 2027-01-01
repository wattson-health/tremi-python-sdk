from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .discovered_collection import DiscoveredCollection


class DiscoverRecordsResult(BaseModel):
    """Value-free discovery result bound to the supplied capture.

    :param collections: Collections in observed order. An empty list means no collections were discovered.
    :type collections: List[DiscoveredCollection]
    """

    collections: List[DiscoveredCollection] = Field(
        description="Collections in observed order. An empty list means no collections were discovered."
    )
