from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .finding_descriptor import FindingDescriptor
from .field_hint import FieldHint
from .observed_relationship import ObservedRelationship


class MappingInteractions(BaseModel):
    """Selected scalar descriptors and explicitly shared hints.

    :param findings: Approved scalar descriptors in order. Never include the result values.
    :type findings: List[FindingDescriptor]
    :param hints: Up to eight explicitly shared key and label pairs with distinct keys. Omit to withhold learned hints., defaults to None
    :type hints: List[FieldHint], optional
    :param observed_relationships: Qualified live observations associated with known structural identities. Shared only with permission and never disclosed to the provider., defaults to None
    :type observed_relationships: List[ObservedRelationship], optional
    """

    findings: List[FindingDescriptor] = Field(
        description="Approved scalar descriptors in order. Never include the result values."
    )
    hints: Optional[List[FieldHint]] = Field(
        default=None,
        description="Up to eight explicitly shared key and label pairs with distinct keys. Omit to withhold learned hints.",
    )
    observed_relationships: Optional[List[ObservedRelationship]] = Field(
        default=None,
        description="Qualified live observations associated with known structural identities. Shared only with permission and never disclosed to the provider.",
    )
