from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class StrategyValidationWarning(BaseModel):
    """Describe a finding and its effect on workflow publication or activation.

    :param code: Stable category identifying the kind of workflow finding.
    :type code: str
    :param path: Dot-separated wire field path with zero-based list indices, rooted at config or draft_setup.
    :type path: str
    :param message: Explain what to review or change in the workflow.
    :type message: str
    :param blocks_publication: True when this must be resolved before publishing or enabling. The draft can still be saved.
    :type blocks_publication: bool
    """

    code: str = Field(
        description="Stable category identifying the kind of workflow finding."
    )
    path: str = Field(
        description="Dot-separated wire field path with zero-based list indices, rooted at config or draft_setup."
    )
    message: str = Field(
        description="Explain what to review or change in the workflow."
    )
    blocks_publication: bool = Field(
        description="True when this must be resolved before publishing or enabling. The draft can still be saved."
    )
