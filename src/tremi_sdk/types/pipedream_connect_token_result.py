from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class PipedreamConnectTokenResult(BaseModel):
    """PipedreamConnectTokenResult

    :param token: Short-lived credential issued by Pipedream for the Connect authorization session.
    :type token: str
    :param connect_link_url: Short-lived URL the account owner opens to authorize access.
    :type connect_link_url: str
    :param expires_at: Time after which this link, session, or authorization can no longer be used.
    :type expires_at: str
    :param session_id: ID of the Connect session used to complete or check authorization., defaults to None
    :type session_id: str, optional
    """

    token: str = Field(
        description="Short-lived credential issued by Pipedream for the Connect authorization session."
    )
    connect_link_url: str = Field(
        description="Short-lived URL the account owner opens to authorize access."
    )
    expires_at: str = Field(
        description="Time after which this link, session, or authorization can no longer be used."
    )
    session_id: Optional[str] = Field(
        default=None,
        description="ID of the Connect session used to complete or check authorization.",
    )
