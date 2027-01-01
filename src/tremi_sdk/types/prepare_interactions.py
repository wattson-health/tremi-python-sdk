from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .page_node_ref import PageNodeRef


class PrepareInteractions(BaseModel):
    """Exact edited or selected text and optional destination.

    :param output_text: Exact text edited by the user. Blank explicitly withholds evidence and prevents run fallback., defaults to None
    :type output_text: str, optional
    :param selected_text: Explicitly selected evidence. Blank never widens the scope., defaults to None
    :type selected_text: str, optional
    :param run_id: Run to resolve from the workspace. May accompany selected text., defaults to None
    :type run_id: str, optional
    :param destination: One observed node, qualified by its page even in a single-page collection., defaults to None
    :type destination: PageNodeRef, optional
    """

    output_text: Optional[str] = Field(
        default=None,
        description="Exact text edited by the user. Blank explicitly withholds evidence and prevents run fallback.",
    )
    selected_text: Optional[str] = Field(
        default=None,
        description="Explicitly selected evidence. Blank never widens the scope.",
    )
    run_id: Optional[str] = Field(
        default=None,
        description="Run to resolve from the workspace. May accompany selected text.",
    )
    destination: Optional[PageNodeRef] = Field(
        default=None,
        description="One observed node, qualified by its page even in a single-page collection.",
    )
