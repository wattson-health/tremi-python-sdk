from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class StrategyActionFollowUpSchema(BaseModel):
    """Start another run of this Strategy after a matching successful action. The result path is read from the action's normalized payload. The retry count is a declared integer run input, copied and incremented on each successor.

    :param result_json_path: Path to the desired value in a prior action result.
    :type result_json_path: str
    :param equals: Value the rule compares against the current input or observation.
    :type equals: str
    :param retry_count_input: Automation input used to track the number of follow-up attempts in the workflow.
    :type retry_count_input: str
    :param max_retries: Maximum extra attempts allowed after the first attempt.
    :type max_retries: int
    :param delay_days: Number of days to wait before creating or executing the scheduled work.
    :type delay_days: int
    """

    result_json_path: str = Field(
        description="Path to the desired value in a prior action result."
    )
    equals: str = Field(
        description="Value the rule compares against the current input or observation."
    )
    retry_count_input: str = Field(
        description="Automation input used to track the number of follow-up attempts in the workflow."
    )
    max_retries: int = Field(
        description="Maximum extra attempts allowed after the first attempt."
    )
    delay_days: int = Field(
        description="Number of days to wait before creating or executing the scheduled work."
    )
