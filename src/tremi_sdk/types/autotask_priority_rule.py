from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AutotaskPriorityRule(BaseModel):
    """Describe a priority's eligibility and elapsed-hour ticket deadline. ``company_matched`` permits this priority for a recognized company. Unmatched companies always use the connection's fallback priority instead.

    :param company_matched: Whether this priority can be selected for a recognized company. An unmatched company uses the configured fallback priority.
    :type company_matched: bool
    :param due_date_delta: Nonnegative hours to add when computing the ticket deadline for this priority.
    :type due_date_delta: float
    """

    company_matched: bool = Field(
        description="Whether this priority can be selected for a recognized company. An unmatched company uses the configured fallback priority."
    )
    due_date_delta: float = Field(
        description="Nonnegative hours to add when computing the ticket deadline for this priority."
    )
