from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .node_reference import NodeReference


class OutputMapping(BaseModel):
    """One compatible association in the requested finding order.

    :param finding_ref: Exact request-local finding identity, distinct from the finding key.
    :type finding_ref: str
    :param destination: A portable qualified observation reference.
    :type destination: NodeReference
    :param reason: Why this target is compatible with the finding.
    :type reason: str
    """

    finding_ref: str = Field(
        description="Exact request-local finding identity, distinct from the finding key."
    )
    destination: NodeReference = Field(
        description="A portable qualified observation reference."
    )
    reason: str = Field(description="Why this target is compatible with the finding.")
