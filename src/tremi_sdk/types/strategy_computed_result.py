from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .strategy_computed_parameter import StrategyComputedParameter


class StrategyComputedResult(BaseModel):
    """Computation timing and the ordered saved parameters for workflow review.

    :param id: UUID of this calculation result for the run.
    :type id: str
    :param computed_at: Time the current calculation result was produced.
    :type computed_at: str
    :param source_revision: Revision of the inputs or analysis from which this result was calculated.
    :type source_revision: int
    :param duration_ms: Elapsed time in milliseconds for the operation or calculation.
    :type duration_ms: int
    :param outdated: Whether the result was calculated from an earlier source revision.
    :type outdated: bool
    :param parameters: Named values captured, merged or computed for this result.
    :type parameters: List[StrategyComputedParameter]
    """

    id: str = Field(description="UUID of this calculation result for the run.")
    computed_at: str = Field(
        description="Time the current calculation result was produced."
    )
    source_revision: int = Field(
        description="Revision of the inputs or analysis from which this result was calculated."
    )
    duration_ms: int = Field(
        description="Elapsed time in milliseconds for the operation or calculation."
    )
    outdated: bool = Field(
        description="Whether the result was calculated from an earlier source revision."
    )
    parameters: List[StrategyComputedParameter] = Field(
        description="Named values captured, merged or computed for this result."
    )
