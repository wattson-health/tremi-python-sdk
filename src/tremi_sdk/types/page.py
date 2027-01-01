from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .page_node import PageNode
from .page_selection import PageSelection


class Page(BaseModel):
    """A single authorized capture. Browser handles and hidden state stay local.

    :param ref: Opaque identity within this request, independent of browser state.
    :type ref: str
    :param origin: Canonical HTTP or HTTPS origin without a path.
    :type origin: str
    :param layout: Optional structural layout identity., defaults to None
    :type layout: str, optional
    :param title: Rendered page title., defaults to None
    :type title: str, optional
    :param nodes: Reading order, with parents before descendants. Equal text at different references is distinct.
    :type nodes: List[PageNode]
    :param complete: True if all authorized visible evidence was captured.
    :type complete: bool
    :param omissions: Known omissions or truncation reasons, in capture order., defaults to None
    :type omissions: List[str], optional
    :param selection: Selected rendered text and its optional source., defaults to None
    :type selection: PageSelection, optional
    """

    ref: str = Field(
        description="Opaque identity within this request, independent of browser state."
    )
    origin: str = Field(description="Canonical HTTP or HTTPS origin without a path.")
    layout: Optional[str] = Field(
        default=None, description="Optional structural layout identity."
    )
    title: Optional[str] = Field(default=None, description="Rendered page title.")
    nodes: List[PageNode] = Field(
        description="Reading order, with parents before descendants. Equal text at different references is distinct."
    )
    complete: bool = Field(
        description="True if all authorized visible evidence was captured."
    )
    omissions: Optional[List[str]] = Field(
        default=None,
        description="Known omissions or truncation reasons, in capture order.",
    )
    selection: Optional[PageSelection] = Field(
        default=None, description="Selected rendered text and its optional source."
    )
