from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .strategy_configuration import StrategyConfiguration


class StrategyConfigurationSaveRequest(BaseModel):
    """Save executable workflow content without changing its live projection.

    :param expected_draft_revision: Copy draft_revision from the configuration you reviewed. If someone saves another edit first, refresh the draft and review the changes before submitting again.
    :type expected_draft_revision: int
    :param configuration: Workflow settings saved independently of the live identity.
    :type configuration: StrategyConfiguration
    """

    expected_draft_revision: int = Field(
        description="Copy draft_revision from the configuration you reviewed. If someone saves another edit first, refresh the draft and review the changes before submitting again."
    )
    configuration: StrategyConfiguration = Field(
        description="Workflow settings saved independently of the live identity."
    )
