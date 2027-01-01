from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel


class StrategyTestPreview(BaseModel):
    """Select exactly one saved communication and optionally render its review.

    :param inputs: Omit for the selected input fields. Supply values by input key to review the actual send. Omitted optional inputs use the saved defaults., defaults to None
    :type inputs: Dict[str, Any], optional
    :param pursuit_step_key: Stable key of the selected communication.
    :type pursuit_step_key: str
    :param expected_draft_revision: Reviewed draft revision, including zero. Requires Read / Run / Create. Omit for a published test., defaults to None
    :type expected_draft_revision: int, optional
    :param expected_published_version: Reviewed current publication. Omit for a draft test. A newer publication invalidates this selection., defaults to None
    :type expected_published_version: int, optional
    :param expected_initial_version: Required only for an initial saved configuration with no shared draft or publication. Use the automation version alongside the draft revision., defaults to None
    :type expected_initial_version: int, optional
    """

    inputs: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Omit for the selected input fields. Supply values by input key to review the actual send. Omitted optional inputs use the saved defaults.",
    )
    pursuit_step_key: str = Field(
        description="Stable key of the selected communication."
    )
    expected_draft_revision: Optional[int] = Field(
        default=None,
        description="Reviewed draft revision, including zero. Requires Read / Run / Create. Omit for a published test.",
    )
    expected_published_version: Optional[int] = Field(
        default=None,
        description="Reviewed current publication. Omit for a draft test. A newer publication invalidates this selection.",
    )
    expected_initial_version: Optional[int] = Field(
        default=None,
        description="Required only for an initial saved configuration with no shared draft or publication. Use the automation version alongside the draft revision.",
    )
