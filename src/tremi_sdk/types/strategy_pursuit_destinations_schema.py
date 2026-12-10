from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class StrategyPursuitDestinationsSchema(BaseModel):
    """Reference the shared recipients frozen onto a Communication sequence. Communication owns one phone recipient for Call, Chat, and Message dispatches and one email recipient for Email dispatches. Strategy mirrors that contract instead of allowing individual pursuit steps to select different recipients. Fields: phone_number_input: Required phone-number input used by every phone-based pursuit step, or ``None`` when the sequence has no such step. email_input: Required email input used by every email pursuit step, or ``None`` when the sequence has no email step.

    :param phone_number_input: Key of the run input supplying the recipient's phone number., defaults to None
    :type phone_number_input: str, optional
    :param email_input: Key of the automation input that supplies an email address at run time., defaults to None
    :type email_input: str, optional
    """

    phone_number_input: Optional[str] = Field(
        default=None,
        description="Key of the run input supplying the recipient's phone number.",
    )
    email_input: Optional[str] = Field(
        default=None,
        description="Key of the automation input that supplies an email address at run time.",
    )
