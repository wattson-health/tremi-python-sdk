from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel


class PublicAutomationRunRequest(BaseModel):
    """Accept input values for an enabled automation.

    :param inputs: Values keyed by automation input name. Supply the required inputs using the types shown by Get an automation.
    :type inputs: Dict[str, Any]
    :param metadata: Optional caller-chosen keys and JSON values saved on this run., defaults to None
    :type metadata: Dict[str, Any], optional
    :param scheduled_at: Future first-outreach time with an explicit timezone offset. Use the designated input instead when the workflow config selects one., defaults to None
    :type scheduled_at: str, optional
    """

    inputs: Dict[str, Any] = Field(
        description="Values keyed by automation input name. Supply the required inputs using the types shown by Get an automation."
    )
    metadata: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Optional caller-chosen keys and JSON values saved on this run.",
    )
    scheduled_at: Optional[str] = Field(
        default=None,
        description="Future first-outreach time with an explicit timezone offset. Use the designated input instead when the workflow config selects one.",
    )
