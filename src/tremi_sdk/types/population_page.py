from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .population_node import PopulationNode


class PopulationPage(BaseModel):
    """Page descriptors with no inline captured values or selected text.

    :param ref: Opaque identity within this request, independent of browser state.
    :type ref: str
    :param origin: Canonical HTTP or HTTPS origin without a path.
    :type origin: str
    :param layout: Optional structural layout identity., defaults to None
    :type layout: str, optional
    :param title: Rendered page title., defaults to None
    :type title: str, optional
    :param nodes: Descriptor nodes in capture order.
    :type nodes: List[PopulationNode]
    :param complete: True if all authorized visible evidence was captured.
    :type complete: bool
    :param omissions: Known omissions or truncation reasons, in capture order., defaults to None
    :type omissions: List[str], optional
    """

    ref: str = Field(
        description="Opaque identity within this request, independent of browser state."
    )
    origin: str = Field(description="Canonical HTTP or HTTPS origin without a path.")
    layout: Optional[str] = Field(
        default=None, description="Optional structural layout identity."
    )
    title: Optional[str] = Field(default=None, description="Rendered page title.")
    nodes: List[PopulationNode] = Field(
        description="Descriptor nodes in capture order."
    )
    complete: bool = Field(
        description="True if all authorized visible evidence was captured."
    )
    omissions: Optional[List[str]] = Field(
        default=None,
        description="Known omissions or truncation reasons, in capture order.",
    )
