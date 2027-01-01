from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .working_draft import WorkingDraft
from .draft_target import DraftTarget


class EditorAutomation(BaseModel):
    """Exact working draft, including changes that have not been saved.

    :param working_draft: Complete native authoring state, including input defaults and pending setup., defaults to None
    :type working_draft: WorkingDraft, optional
    :param target: Optimistic identity of the persisted automation independent of working edits., defaults to None
    :type target: DraftTarget, optional
    """

    working_draft: Optional[WorkingDraft] = Field(
        default=None,
        description="Complete native authoring state, including input defaults and pending setup.",
    )
    target: Optional[DraftTarget] = Field(
        default=None,
        description="Optimistic identity of the persisted automation independent of working edits.",
    )
