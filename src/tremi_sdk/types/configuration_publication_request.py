from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel


class ConfigurationPublicationRequest(BaseModel):
    """Idempotent publication of the exact draft the user reviewed.

    :param expected_draft_revision: Copy draft_revision from the configuration you reviewed. If someone saves another edit first, refresh the draft and review the changes before submitting again.
    :type expected_draft_revision: int
    :param idempotency_key: Generate a UUID for this publication. If a response is lost, retry the same publication with the same UUID to retrieve its outcome. Use a new UUID for a different publication.
    :type idempotency_key: str
    :param activate: True enables the automation during successful publication after its activation checks pass. An already enabled automation stays enabled. False, the default, publishes while retaining the current enabled or disabled state. Failed activation leaves the previous published configuration in place., defaults to None
    :type activate: bool, optional
    :param dependency_versions: Optional map with configured capability UUIDs as keys and their reviewed positive integer versions as values. When supplied, cover the dependencies reported by preflight. An omitted map leaves publication to run its normal dependency and readiness checks without a caller-supplied version comparison., defaults to None
    :type dependency_versions: Dict[str, int], optional
    """

    expected_draft_revision: int = Field(
        description="Copy draft_revision from the configuration you reviewed. If someone saves another edit first, refresh the draft and review the changes before submitting again."
    )
    idempotency_key: str = Field(
        description="Generate a UUID for this publication. If a response is lost, retry the same publication with the same UUID to retrieve its outcome. Use a new UUID for a different publication."
    )
    activate: Optional[bool] = Field(
        default=None,
        description="True enables the automation during successful publication after its activation checks pass. An already enabled automation stays enabled. False, the default, publishes while retaining the current enabled or disabled state. Failed activation leaves the previous published configuration in place.",
    )
    dependency_versions: Optional[Dict[str, int]] = Field(
        default=None,
        description="Optional map with configured capability UUIDs as keys and their reviewed positive integer versions as values. When supplied, cover the dependencies reported by preflight. An omitted map leaves publication to run its normal dependency and readiness checks without a caller-supplied version comparison.",
    )
