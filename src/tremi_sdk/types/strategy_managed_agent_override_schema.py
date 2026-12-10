from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class StrategyManagedAgentOverrideSchema(BaseModel):
    """Select a managed agent independently of the channel's objective prompt. A blank ID retains the global agent. Version and tag select that effective agent's revision; neither set delegates version selection to Retell.

    :param agent_id_override: Retell agent ID to use for this outreach step in place of the normal agent., defaults to None
    :type agent_id_override: str, optional
    :param agent_version: Numbered Retell agent version, when an explicit version is selected or recorded., defaults to None
    :type agent_version: int, optional
    :param agent_tag: Retell agent release tag to use when resolving a deployed version., defaults to None
    :type agent_tag: str, optional
    """

    agent_id_override: Optional[str] = Field(
        default=None,
        description="Retell agent ID to use for this outreach step in place of the normal agent.",
    )
    agent_version: Optional[int] = Field(
        default=None,
        description="Numbered Retell agent version, when an explicit version is selected or recorded.",
    )
    agent_tag: Optional[str] = Field(
        default=None,
        description="Retell agent release tag to use when resolving a deployed version.",
    )
