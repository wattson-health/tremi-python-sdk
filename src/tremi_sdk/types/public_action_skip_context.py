from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .public_action_skip_controls import PublicActionSkipControls
from .action_replacement_field import ActionReplacementField


class PublicActionSkipContext(BaseModel):
    """Show the revisions and replacement fields needed to skip an action.

    :param analysis_revision: Revision of the visible analysis. Send the current revision with a correction to avoid overwriting later changes.
    :type analysis_revision: int
    :param acknowledgment_revision: Revision of the run's review acknowledgment. Send the value from the current analysis to protect against stale edits and actions.
    :type acknowledgment_revision: int
    :param controls: Show whether the action can be skipped and which version to review.
    :type controls: PublicActionSkipControls
    :param fields: Field definitions available on this component or chosen analysis.
    :type fields: List[ActionReplacementField]
    :param continuation_notice: Text for explaining how the current workflow continues after this step.
    :type continuation_notice: str
    """

    analysis_revision: int = Field(
        description="Revision of the visible analysis. Send the current revision with a correction to avoid overwriting later changes."
    )
    acknowledgment_revision: int = Field(
        description="Revision of the run's review acknowledgment. Send the value from the current analysis to protect against stale edits and actions."
    )
    controls: PublicActionSkipControls = Field(
        description="Show whether the action can be skipped and which version to review."
    )
    fields: List[ActionReplacementField] = Field(
        description="Field definitions available on this component or chosen analysis."
    )
    continuation_notice: str = Field(
        description="Text for explaining how the current workflow continues after this step."
    )
