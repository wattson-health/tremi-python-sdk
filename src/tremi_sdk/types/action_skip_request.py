from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel


class ActionSkipRequest(BaseModel):
    """Bind a skip and optional canonical replacement to the displayed run state.

    :param analysis_revision: Revision of the visible analysis. Send the current revision with a correction to avoid overwriting later changes.
    :type analysis_revision: int
    :param acknowledgment_revision: Revision of the run's review acknowledgment. Send the value from the current analysis to protect against stale edits and actions.
    :type acknowledgment_revision: int
    :param observed_action_version: Current action evidence token from the action detail. Send it to reject commands based on old evidence.
    :type observed_action_version: str
    :param replacement_result: Result to record when the action is skipped or handled by the caller., defaults to None
    :type replacement_result: Dict[str, Any], optional
    """

    analysis_revision: int = Field(
        description="Revision of the visible analysis. Send the current revision with a correction to avoid overwriting later changes."
    )
    acknowledgment_revision: int = Field(
        description="Revision of the run's review acknowledgment. Send the value from the current analysis to protect against stale edits and actions."
    )
    observed_action_version: str = Field(
        description="Current action evidence token from the action detail. Send it to reject commands based on old evidence."
    )
    replacement_result: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Result to record when the action is skipped or handled by the caller.",
    )
