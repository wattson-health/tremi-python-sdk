from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class DraftTarget(BaseModel):
    """Optimistic identity of the persisted automation independent of working edits.

    :param automation_id: Existing automation in the authenticated workspace.
    :type automation_id: str
    :param draft_revision: Current configuration draft revision, including zero before the first save.
    :type draft_revision: int
    :param version: Current executable automation version.
    :type version: int
    """

    automation_id: str = Field(
        description="Existing automation in the authenticated workspace."
    )
    draft_revision: int = Field(
        description="Current configuration draft revision, including zero before the first save."
    )
    version: int = Field(description="Current executable automation version.")
