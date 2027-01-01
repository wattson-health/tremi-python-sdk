from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .operation_match import OperationMatch


class MatchOperationResultDestination(BaseModel):
    """Editable destination or null.

    :param page_ref: Included page reference.
    :type page_ref: str
    :param ref: Local reference on the specified page.
    :type ref: str
    """

    page_ref: str = Field(description="Included page reference.")
    ref: str = Field(description="Local reference on the specified page.")


class MatchOperationResult(BaseModel):
    """Ordered matches and an optional destination.

    :param matches: At most one association per offered input key.
    :type matches: List[OperationMatch]
    :param summary: Concise explanation of the suggestions.
    :type summary: str
    :param destination: Editable destination or null.
    :type destination: MatchOperationResultDestination
    """

    matches: List[OperationMatch] = Field(
        description="At most one association per offered input key."
    )
    summary: str = Field(description="Concise explanation of the suggestions.")
    destination: Optional[MatchOperationResultDestination] = Field(
        description="Editable destination or null."
    )
