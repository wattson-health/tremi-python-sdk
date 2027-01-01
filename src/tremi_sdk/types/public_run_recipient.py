from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class PublicRunRecipient(BaseModel):
    """Bounded run identification from permitted communication destinations and selected values.

    :param contact_names: Names of saved contacts matched by visible destinations in this run's organization. An empty list means no eligible saved name. Several names can match the same run.
    :type contact_names: List[str]
    :param contact_name_fallback: Configured run display name from a safe scalar input or string metadata value when no eligible saved contact name exists. Null for unselected, unavailable, protected or derived sources.
    :type contact_name_fallback: str
    :param phone_number: Run-wide phone destination, or null when no eligible visible number is available.
    :type phone_number: str
    :param email: Run-wide email destination, or null when no eligible visible email is available.
    :type email: str
    """

    contact_names: List[str] = Field(
        description="Names of saved contacts matched by visible destinations in this run's organization. An empty list means no eligible saved name. Several names can match the same run."
    )
    contact_name_fallback: Optional[str] = Field(
        description="Configured run display name from a safe scalar input or string metadata value when no eligible saved contact name exists. Null for unselected, unavailable, protected or derived sources."
    )
    phone_number: Optional[str] = Field(
        description="Run-wide phone destination, or null when no eligible visible number is available."
    )
    email: Optional[str] = Field(
        description="Run-wide email destination, or null when no eligible visible email is available."
    )
