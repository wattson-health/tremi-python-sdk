from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class CommunicationAnalysisReference(BaseModel):
    """Locate the immutable identity of the attempt's analysis within a run.

    :param run_id: Owning run whose analysis endpoint exposes this result.
    :type run_id: str
    :param result_id: Result to select within that run's analysis.
    :type result_id: str
    :param step_key: Stable pursuit step or incoming entry that produced the result.
    :type step_key: str
    """

    run_id: str = Field(
        description="Owning run whose analysis endpoint exposes this result."
    )
    result_id: str = Field(description="Result to select within that run's analysis.")
    step_key: str = Field(
        description="Stable pursuit step or incoming entry that produced the result."
    )
