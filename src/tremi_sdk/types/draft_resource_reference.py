from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class DraftResourceReference(BaseModel):
    """Identify one pending setup resource by its stable workflow-local key.

    :param setup_resource: Key referring to a resource in the draft's setup collection.
    :type setup_resource: str
    """

    setup_resource: str = Field(
        description="Key referring to a resource in the draft's setup collection."
    )
