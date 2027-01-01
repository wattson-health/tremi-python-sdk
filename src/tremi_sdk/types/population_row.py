from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .proposed_slot import ProposedSlot
from .unresolved_slot import UnresolvedSlot


class PopulationRowRecord(BaseModel):
    """Underlying record, or null for a page form.

    :param page_ref: Included page reference.
    :type page_ref: str
    :param ref: Local reference on the specified page.
    :type ref: str
    """

    page_ref: str = Field(description="Included page reference.")
    ref: str = Field(description="Local reference on the specified page.")


# Union type for PopulationRowSlotsItem
# Pydantic will attempt to validate against each type in order
PopulationRowSlotsItem = Union[ProposedSlot, UnresolvedSlot]
# TypeAdapter for runtime validation of PopulationRowSlotsItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PopulationRowSlotsItem_adapter = TypeAdapter(PopulationRowSlotsItem)


class PopulationRow(BaseModel):
    """One form row with the exact requested slots in order.

    :param row_ref: Request-local row identity.
    :type row_ref: str
    :param record: Underlying record, or null for a page form.
    :type record: PopulationRowRecord
    :param slots: Exactly one result per requested input key.
    :type slots: List[PopulationRowSlotsItem]
    """

    row_ref: str = Field(description="Request-local row identity.")
    record: Optional[PopulationRowRecord] = Field(
        description="Underlying record, or null for a page form."
    )
    slots: List[PopulationRowSlotsItem] = Field(
        description="Exactly one result per requested input key."
    )
