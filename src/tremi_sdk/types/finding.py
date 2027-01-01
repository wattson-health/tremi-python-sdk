from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .type2c7enum import Type2c7Enum
from .node_reference import NodeReference


class Finding(BaseModel):
    """One additional conversation finding and its optional page association.

    :param key: Stable extraction key.
    :type key: str
    :param label: Display label.
    :type label: str
    :param description: What the conversation should establish.
    :type description: str
    :param type: type
    :type type: Type2c7Enum
    :param choices: Allowed enum values, otherwise empty.
    :type choices: List[str]
    :param required: Whether to prioritize this question.
    :type required: bool
    :param destination_ref: Suggested editable control, or null for no mapping.
    :type destination_ref: NodeReference
    """

    key: str = Field(description="Stable extraction key.")
    label: str = Field(description="Display label.")
    description: str = Field(description="What the conversation should establish.")
    type: Type2c7Enum
    choices: List[str] = Field(description="Allowed enum values, otherwise empty.")
    required: bool = Field(description="Whether to prioritize this question.")
    destination_ref: Optional[NodeReference] = Field(
        description="Suggested editable control, or null for no mapping."
    )
