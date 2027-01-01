from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .page_node_ref import PageNodeRef
from .population_input_state import PopulationInputState
from .source_reference import SourceReference
from .confirmed_source import ConfirmedSource
from .source_compatibility import SourceCompatibility


class PopulateRow(BaseModel):
    """One form row and its ordered inputs and exact eligible source scope.

    :param row_ref: Unique request-local form row identity.
    :type row_ref: str
    :param record: Exact captured record, or null for single-page form evidence.
    :type record: PageNodeRef
    :param page_ref: Page scope for the form. A record, when supplied, must belong to this page., defaults to None
    :type page_ref: str, optional
    :param input_keys: Distinct input keys in form order. Empty selects no inputs.
    :type input_keys: List[str]
    :param states: Protected and blank input states without values., defaults to None
    :type states: List[PopulationInputState], optional
    :param sources: Exact eligible sources. Empty excludes every source. Omit to use the chosen row or form only., defaults to None
    :type sources: List[SourceReference], optional
    :param confirmed: Previously confirmed relationships resolved to current form sources., defaults to None
    :type confirmed: List[ConfirmedSource], optional
    :param compatibility: Non-value eligibility evidence for each observed candidate and input., defaults to None
    :type compatibility: List[SourceCompatibility], optional
    """

    row_ref: str = Field(description="Unique request-local form row identity.")
    record: Optional[PageNodeRef] = Field(
        description="Exact captured record, or null for single-page form evidence."
    )
    page_ref: Optional[str] = Field(
        default=None,
        description="Page scope for the form. A record, when supplied, must belong to this page.",
    )
    input_keys: List[str] = Field(
        description="Distinct input keys in form order. Empty selects no inputs."
    )
    states: Optional[List[PopulationInputState]] = Field(
        default=None, description="Protected and blank input states without values."
    )
    sources: Optional[List[SourceReference]] = Field(
        default=None,
        description="Exact eligible sources. Empty excludes every source. Omit to use the chosen row or form only.",
    )
    confirmed: Optional[List[ConfirmedSource]] = Field(
        default=None,
        description="Previously confirmed relationships resolved to current form sources.",
    )
    compatibility: Optional[List[SourceCompatibility]] = Field(
        default=None,
        description="Non-value eligibility evidence for each observed candidate and input.",
    )
