from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .ai_prepared_edit_mode_enum import AiPreparedEditModeEnum


class PreparedOperationResultDestination(BaseModel):
    """Suggested editable internal target. Null permits manual copying.

    :param page_ref: Included page reference.
    :type page_ref: str
    :param ref: Local reference on the specified page.
    :type ref: str
    """

    page_ref: str = Field(description="Included page reference.")
    ref: str = Field(description="Local reference on the specified page.")


class PreparedOperationResult(BaseModel):
    """Proposed text only, with an optional destination for later approval.

    :param text: Prepared text for review or manual copying.
    :type text: str
    :param mode: mode
    :type mode: AiPreparedEditModeEnum
    :param destination: Suggested editable internal target. Null permits manual copying.
    :type destination: PreparedOperationResultDestination
    :param reason: Why the proposal fits the selected evidence.
    :type reason: str
    """

    text: str = Field(description="Prepared text for review or manual copying.")
    mode: AiPreparedEditModeEnum
    destination: Optional[PreparedOperationResultDestination] = Field(
        description="Suggested editable internal target. Null permits manual copying."
    )
    reason: str = Field(description="Why the proposal fits the selected evidence.")
