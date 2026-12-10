from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class EmailContent(BaseModel):
    """Persisted subject and body variants for this email attempt.

    :param subject: Subject line of the rendered email.
    :type subject: str
    :param text_body: Plain-text rendition of the captured email.
    :type text_body: str
    :param html_body: HTML rendition of the captured email. Treat it as message content.
    :type html_body: str
    """

    subject: str = Field(description="Subject line of the rendered email.")
    text_body: str = Field(description="Plain-text rendition of the captured email.")
    html_body: str = Field(
        description="HTML rendition of the captured email. Treat it as message content."
    )
