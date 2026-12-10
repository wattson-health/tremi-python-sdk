from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .public_configured_capability import PublicConfiguredCapability


class PaginatedPublicConfiguredCapabilityList(BaseModel):
    """PaginatedPublicConfiguredCapabilityList

    :param count: Total number of records matching the current query before pagination.
    :type count: int
    :param next: URL of the next matching page. Null on the last page., defaults to None
    :type next: str, optional
    :param previous: URL of the preceding matching page. Null on the first page., defaults to None
    :type previous: str, optional
    :param results: Entries returned on this page or in the current discovery result.
    :type results: List[PublicConfiguredCapability]
    """

    count: int = Field(
        description="Total number of records matching the current query before pagination."
    )
    next: Optional[str] = Field(
        default=None,
        description="URL of the next matching page. Null on the last page.",
    )
    previous: Optional[str] = Field(
        default=None,
        description="URL of the preceding matching page. Null on the first page.",
    )
    results: List[PublicConfiguredCapability] = Field(
        description="Entries returned on this page or in the current discovery result."
    )
