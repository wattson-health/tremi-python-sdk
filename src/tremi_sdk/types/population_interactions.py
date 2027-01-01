from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .populate_row import PopulateRow
from .page_node_ref import PageNodeRef
from .column_choice import ColumnChoice
from .column_compatibility import ColumnCompatibility
from .population_fact import PopulationFact


class PopulationInteractions(BaseModel):
    """One form scope or one collection scope with unique ordered references.

    :param rows: Form rows in order. Explicitly empty selects no rows., defaults to None
    :type rows: List[PopulateRow], optional
    :param collection: One observed node, qualified by its page even in a single-page collection., defaults to None
    :type collection: PageNodeRef, optional
    :param collection_layout: Fingerprint of the full selected collection used to verify saved column associations., defaults to None
    :type collection_layout: str, optional
    :param columns: Explicit column choices including clears., defaults to None
    :type columns: List[ColumnChoice], optional
    :param unoffered_recipients: Distinct phone or email input keys with an additional compatible or channel-labelled column excluded from the offer. Values and labels stay in the browser. Can only prevent inference., defaults to None
    :type unoffered_recipients: List[str], optional
    :param column_evidence: Type compatibility descriptors, once per input and offered column., defaults to None
    :type column_evidence: List[ColumnCompatibility], optional
    :param records: Distinct records within this collection. Empty clears the target rows., defaults to None
    :type records: List[PageNodeRef], optional
    :param facts: Explicit facts offered as form source descriptors., defaults to None
    :type facts: List[PopulationFact], optional
    """

    rows: Optional[List[PopulateRow]] = Field(
        default=None,
        description="Form rows in order. Explicitly empty selects no rows.",
    )
    collection: Optional[PageNodeRef] = Field(
        default=None,
        description="One observed node, qualified by its page even in a single-page collection.",
    )
    collection_layout: Optional[str] = Field(
        default=None,
        description="Fingerprint of the full selected collection used to verify saved column associations.",
    )
    columns: Optional[List[ColumnChoice]] = Field(
        default=None, description="Explicit column choices including clears."
    )
    unoffered_recipients: Optional[List[str]] = Field(
        default=None,
        description="Distinct phone or email input keys with an additional compatible or channel-labelled column excluded from the offer. Values and labels stay in the browser. Can only prevent inference.",
    )
    column_evidence: Optional[List[ColumnCompatibility]] = Field(
        default=None,
        description="Type compatibility descriptors, once per input and offered column.",
    )
    records: Optional[List[PageNodeRef]] = Field(
        default=None,
        description="Distinct records within this collection. Empty clears the target rows.",
    )
    facts: Optional[List[PopulationFact]] = Field(
        default=None, description="Explicit facts offered as form source descriptors."
    )
