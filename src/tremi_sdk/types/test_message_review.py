from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class TestMessageReview(BaseModel):
    """The visible delivery details produced by the Communication bridge.

    :param sender: Resolved sending phone number or email address.
    :type sender: str
    :param to: Normalized recipient phone number or email address.
    :type to: str
    :param cc: Deduplicated email copies excluding To. Empty for other channels.
    :type cc: List[str]
    :param subject: Rendered email subject. Empty for other channels.
    :type subject: str
    :param content: Rendered SMS or email body or available call or chat instructions. Empty when the external agent owns the instructions.
    :type content: str
    :param digest: Confirmation value for this specific review. Pass it as expected_preview_digest when sending.
    :type digest: str
    """

    sender: str = Field(description="Resolved sending phone number or email address.")
    to: str = Field(description="Normalized recipient phone number or email address.")
    cc: List[str] = Field(
        description="Deduplicated email copies excluding To. Empty for other channels."
    )
    subject: str = Field(
        description="Rendered email subject. Empty for other channels."
    )
    content: str = Field(
        description="Rendered SMS or email body or available call or chat instructions. Empty when the external agent owns the instructions."
    )
    digest: str = Field(
        description="Confirmation value for this specific review. Pass it as expected_preview_digest when sending."
    )
