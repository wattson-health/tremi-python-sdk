from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .page import Page


class PageContext(BaseModel):
    """Ordered request-local observations with an optional explicitly active page.

    :param pages: Observations in capture order. Use the effective page_capture node and UTF-8 evidence limits across all pages. Defaults are 16,384 nodes and 1 MiB. Absolute ceilings are 32,768 nodes and 2 MiB.
    :type pages: List[Page]
    :param active_page_ref: Exact included page to use for active suggestions. Omission selects no active page., defaults to None
    :type active_page_ref: str, optional
    """

    pages: List[Page] = Field(
        description="Observations in capture order. Use the effective page_capture node and UTF-8 evidence limits across all pages. Defaults are 16,384 nodes and 1 MiB. Absolute ceilings are 32,768 nodes and 2 MiB."
    )
    active_page_ref: Optional[str] = Field(
        default=None,
        description="Exact included page to use for active suggestions. Omission selects no active page.",
    )
