from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .strategy_analysis_result_channel_enum import StrategyAnalysisResultChannelEnum
from .definitions_status_enum import DefinitionsStatusEnum
from .strategy_analysis_parameter import StrategyAnalysisParameter


class StrategyAnalysisResult(BaseModel):
    """Conversation identity, discovery status and its corrected parameters.

    :param id: UUID of the analysis result for this particular conversation.
    :type id: str
    :param communication_record_id: UUID of this individual communication attempt. Use it to read the transcript or message content for that attempt.
    :type communication_record_id: str
    :param step_key: Stable key for the outreach step that owns this attempt or rule.
    :type step_key: str
    :param channel: * `call` - call * `chat` - chat
    :type channel: StrategyAnalysisResultChannelEnum
    :param attempt_number: One-based number of this communication attempt within its dispatch.
    :type attempt_number: int
    :param agent_id: Provider identifier for the Retell agent that will handle the selected channel.
    :type agent_id: str
    :param agent_version: Numbered Retell agent version, when an explicit version is selected or recorded.
    :type agent_version: int
    :param communication_record_url: Relative URL for reading the exact communication attempt identified by communication_record_id, including an earlier retry., defaults to None
    :type communication_record_url: str, optional
    :param definitions_status: * `pending` - pending * `ready` - ready * `unavailable` - unavailable
    :type definitions_status: DefinitionsStatusEnum
    :param supplies_action_inputs: Whether these captured results supply inputs for follow-up actions.
    :type supplies_action_inputs: bool
    :param parameters: Named values captured, merged or computed for this result.
    :type parameters: List[StrategyAnalysisParameter]
    """

    id: str = Field(
        description="UUID of the analysis result for this particular conversation."
    )
    communication_record_id: str = Field(
        description="UUID of this individual communication attempt. Use it to read the transcript or message content for that attempt."
    )
    step_key: str = Field(
        description="Stable key for the outreach step that owns this attempt or rule."
    )
    channel: StrategyAnalysisResultChannelEnum = Field(
        description="* `call` - call * `chat` - chat"
    )
    attempt_number: int = Field(
        description="One-based number of this communication attempt within its dispatch."
    )
    agent_id: str = Field(
        description="Provider identifier for the Retell agent that will handle the selected channel."
    )
    agent_version: Optional[int] = Field(
        description="Numbered Retell agent version, when an explicit version is selected or recorded."
    )
    communication_record_url: Optional[str] = Field(
        default=None,
        description="Relative URL for reading the exact communication attempt identified by communication_record_id, including an earlier retry.",
    )
    definitions_status: DefinitionsStatusEnum = Field(
        description="* `pending` - pending * `ready` - ready * `unavailable` - unavailable"
    )
    supplies_action_inputs: bool = Field(
        description="Whether these captured results supply inputs for follow-up actions."
    )
    parameters: List[StrategyAnalysisParameter] = Field(
        description="Named values captured, merged or computed for this result."
    )
