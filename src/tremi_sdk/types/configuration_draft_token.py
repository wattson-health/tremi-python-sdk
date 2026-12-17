from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ConfigurationDraftToken(BaseModel):
    """Revision of the draft you reviewed. Read the current configuration to obtain it.

    :param expected_draft_revision: Copy draft_revision from the configuration you reviewed. If someone saves another edit first, refresh the draft and review the changes before submitting again.
    :type expected_draft_revision: int
    """

    expected_draft_revision: int = Field(
        description="Copy draft_revision from the configuration you reviewed. If someone saves another edit first, refresh the draft and review the changes before submitting again."
    )
