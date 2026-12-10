from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class StrategyActionRetryPolicySchema(BaseModel):
    """Configure bounded exponential retries for a completion action. Fields: max_attempts: Total action attempts, including the initial attempt. initial_delay_minutes: Delay before the first retry. backoff_multiplier: Multiplier applied after each failed attempt. max_delay_minutes: Upper bound for an individual retry delay.

    :param max_attempts: Maximum total attempts allowed, including the initial attempt., defaults to None
    :type max_attempts: int, optional
    :param initial_delay_minutes: Minutes to wait before the first eligible attempt., defaults to None
    :type initial_delay_minutes: int, optional
    :param backoff_multiplier: Multiplier applied to the retry interval between consecutive attempts., defaults to None
    :type backoff_multiplier: float, optional
    :param max_delay_minutes: Maximum retry delay in minutes after applying backoff., defaults to None
    :type max_delay_minutes: int, optional
    """

    max_attempts: Optional[int] = Field(
        default=None,
        description="Maximum total attempts allowed, including the initial attempt.",
    )
    initial_delay_minutes: Optional[int] = Field(
        default=None, description="Minutes to wait before the first eligible attempt."
    )
    backoff_multiplier: Optional[float] = Field(
        default=None,
        description="Multiplier applied to the retry interval between consecutive attempts.",
    )
    max_delay_minutes: Optional[int] = Field(
        default=None,
        description="Maximum retry delay in minutes after applying backoff.",
    )
