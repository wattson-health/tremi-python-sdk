from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .kind3f9enum import Kind3f9Enum
from .action_mapping import ActionMapping

ActionContentOutcome = typing.Union[
    typing.Literal["success", "failure", "both"], typing.Any
]

ActionContentBodyFormat = typing.Union[
    typing.Literal["none", "json", "form", "text"], typing.Any
]


class ActionContent(BaseModel):
    """Only the approved delta to one completion action.

    :param kind: kind
    :type kind: Kind3f9Enum
    :param target: New target resource, or null to preserve the current choice.
    :type target: str
    :param mappings: Explicit mapping changes. A null source clears a mapping. A literal source can carry a null value.
    :type mappings: List[ActionMapping]
    :param outcome: Updated outcome trigger, or null to preserve the current choice.
    :type outcome: ActionContentOutcome
    :param body_format: Updated HTTP body format, or null to preserve the current choice.
    :type body_format: ActionContentBodyFormat
    """

    kind: Kind3f9Enum
    target: Optional[str] = Field(
        description="New target resource, or null to preserve the current choice."
    )
    mappings: List[ActionMapping] = Field(
        description="Explicit mapping changes. A null source clears a mapping. A literal source can carry a null value."
    )
    outcome: Optional[ActionContentOutcome] = Field(
        description="Updated outcome trigger, or null to preserve the current choice."
    )
    body_format: Optional[ActionContentBodyFormat] = Field(
        description="Updated HTTP body format, or null to preserve the current choice."
    )
