from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .type2c7enum import Type2c7Enum
from .finding_origin import FindingOrigin


class FindingDescriptor(BaseModel):
    """Descriptor identity independent of keys repeated across attempts.

    :param key: Unique finding key used to identify the suggested pair.
    :type key: str
    :param label: Display label of the approved finding.
    :type label: str
    :param type: type
    :type type: Type2c7Enum
    :param description: Meaning of this finding., defaults to None
    :type description: str, optional
    :param choices: Allowed enum labels in display order. Omit for other types., defaults to None
    :type choices: List[str], optional
    :param ref: Unique request-local finding identity.
    :type ref: str
    :param origin: Tie a descriptor to the exact run and owning result class., defaults to None
    :type origin: FindingOrigin, optional
    """

    key: str = Field(
        description="Unique finding key used to identify the suggested pair."
    )
    label: str = Field(description="Display label of the approved finding.")
    type: Type2c7Enum
    description: Optional[str] = Field(
        default=None, description="Meaning of this finding."
    )
    choices: Optional[List[str]] = Field(
        default=None,
        description="Allowed enum labels in display order. Omit for other types.",
    )
    ref: str = Field(description="Unique request-local finding identity.")
    origin: Optional[FindingOrigin] = Field(
        default=None,
        description="Tie a descriptor to the exact run and owning result class.",
    )
