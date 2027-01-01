from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .output_mapping import OutputMapping


class OutputMappingsOperationResult(BaseModel):
    """One-to-one reviewable associations without finding values.

    :param mappings: Reviewed finding destinations, in selection order.
    :type mappings: List[OutputMapping]
    """

    mappings: List[OutputMapping] = Field(
        description="Reviewed finding destinations, in selection order."
    )
