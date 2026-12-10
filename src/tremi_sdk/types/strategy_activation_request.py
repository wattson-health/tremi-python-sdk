from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel


class StrategyActivationRequest(BaseModel):
    """Pin the workflow and exact dependency versions approved for activation.

    :param expected_version: Reviewed version to compare with the saved resource before applying the operation., defaults to None
    :type expected_version: int, optional
    :param dependency_versions: Map each configured capability ID to its version from activation preflight. Pass the reviewed versions to detect changes before enabling the automation., defaults to None
    :type dependency_versions: Dict[str, int], optional
    """

    expected_version: Optional[int] = Field(
        default=None,
        description="Reviewed version to compare with the saved resource before applying the operation.",
    )
    dependency_versions: Optional[Dict[str, int]] = Field(
        default=None,
        description="Map each configured capability ID to its version from activation preflight. Pass the reviewed versions to detect changes before enabling the automation.",
    )
