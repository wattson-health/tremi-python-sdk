from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class PublicPipedreamAccountSync(BaseModel):
    """Complete the sign-in using the local session issued to the same API key.

    :param account_id: Provider-issued ID for the account authorized in this Connect session.
    :type account_id: str
    :param name: Optional Tremi display name for the verified connected account.
    :type name: str
    :param session_id: The session_id returned when the organization API key started Connect.
    :type session_id: str
    """

    account_id: str = Field(
        description="Provider-issued ID for the account authorized in this Connect session."
    )
    name: str = Field(
        description="Optional Tremi display name for the verified connected account."
    )
    session_id: str = Field(
        description="The session_id returned when the organization API key started Connect."
    )
