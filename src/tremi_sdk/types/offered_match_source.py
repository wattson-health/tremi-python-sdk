from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .match_source import MatchSource


class OfferedMatchSource(BaseModel):
    """Only authorized descriptors and qualified source references go to matching.

    :param source: Page field, collection column or supplied fact identity.
    :type source: MatchSource
    :param label: Approved visible source label.
    :type label: str
    :param group: Approved enclosing label, without record data., defaults to None
    :type group: str, optional
    :param input_keys: Distinct selected inputs authorized to use this source.
    :type input_keys: List[str]
    """

    source: MatchSource = Field(
        description="Page field, collection column or supplied fact identity."
    )
    label: str = Field(description="Approved visible source label.")
    group: Optional[str] = Field(
        default=None, description="Approved enclosing label, without record data."
    )
    input_keys: List[str] = Field(
        description="Distinct selected inputs authorized to use this source."
    )
