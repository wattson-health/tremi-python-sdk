from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .autotask_fallback_field_map import AutotaskFallbackFieldMap
from .autotask_priority_rule import AutotaskPriorityRule


class AutotaskCreateTicketConfig(BaseModel):
    """Connection-level defaults and optional organization-owned ticket rules. Missing maps retain direct-value behavior. JSON object keys are parsed as integer Autotask IDs; rule values never depend on a shared spreadsheet cache.

    :param required_fields: Autotask ticket field names that need values. Include a matching default in fallback_field_map for each entry.
    :type required_fields: List[str]
    :param fallback_field_map: Legacy-compatible ticket defaults stored on a Strategy connection.
    :type fallback_field_map: AutotaskFallbackFieldMap
    :param platform_url: Autotask workspace URL used for ticket links.
    :type platform_url: str
    :param ai_agent_name: Display name of the agent handling the conversation used in ticket content.
    :type ai_agent_name: str
    :param priority_map: Optional map from numeric Autotask priority IDs to eligibility and deadline rules., defaults to None
    :type priority_map: Dict[str, AutotaskPriorityRule], optional
    :param issue_subissue_map: Optional map from numeric Autotask issue-type IDs to lists of permitted sub-issue IDs. Include the fallback pair when both fields are required., defaults to None
    :type issue_subissue_map: Dict[str, List[int]], optional
    """

    required_fields: List[str] = Field(
        description="Autotask ticket field names that need values. Include a matching default in fallback_field_map for each entry."
    )
    fallback_field_map: AutotaskFallbackFieldMap = Field(
        description="Legacy-compatible ticket defaults stored on a Strategy connection."
    )
    platform_url: str = Field(
        description="Autotask workspace URL used for ticket links."
    )
    ai_agent_name: str = Field(
        description="Display name of the agent handling the conversation used in ticket content."
    )
    priority_map: Optional[Dict[str, AutotaskPriorityRule]] = Field(
        default=None,
        description="Optional map from numeric Autotask priority IDs to eligibility and deadline rules.",
    )
    issue_subissue_map: Optional[Dict[str, List[int]]] = Field(
        default=None,
        description="Optional map from numeric Autotask issue-type IDs to lists of permitted sub-issue IDs. Include the fallback pair when both fields are required.",
    )
