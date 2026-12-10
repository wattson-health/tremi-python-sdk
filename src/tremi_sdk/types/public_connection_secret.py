from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class PublicConnectionSecret(BaseModel):
    """Accept repeatable replacement without retaining a credential hint.

    :param secret: Replacement credential obtained from the provider, such as a Twilio Auth Token or a SendGrid API key. This field is write-only. Sending the current value again preserves validation; changing it requires the connection to be validated again.
    :type secret: str
    """

    secret: str = Field(
        description="Replacement credential obtained from the provider, such as a Twilio Auth Token or a SendGrid API key. This field is write-only. Sending the current value again preserves validation; changing it requires the connection to be validated again."
    )
