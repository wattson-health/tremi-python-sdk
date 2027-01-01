from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .finding_origin_kind_enum import FindingOriginKindEnum


class FindingOrigin(BaseModel):
    """Tie a descriptor to the exact run and owning result class.

    :param kind: * `individual` - individual * `merged` - merged * `computed` - computed
    :type kind: FindingOriginKindEnum
    :param run_id: Run owning this finding.
    :type run_id: str
    :param result_id: Individual, merged or computed result ID.
    :type result_id: str
    :param attempt_id: Required for an individual conversation result and excluded for other results., defaults to None
    :type attempt_id: str, optional
    """

    kind: FindingOriginKindEnum = Field(
        description="* `individual` - individual * `merged` - merged * `computed` - computed"
    )
    run_id: str = Field(description="Run owning this finding.")
    result_id: str = Field(description="Individual, merged or computed result ID.")
    attempt_id: Optional[str] = Field(
        default=None,
        description="Required for an individual conversation result and excluded for other results.",
    )
