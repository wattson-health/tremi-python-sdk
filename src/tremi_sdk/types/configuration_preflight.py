from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .configuration_blocker import ConfigurationBlocker
from .configuration_dependency import ConfigurationDependency


class ConfigurationPreflight(BaseModel):
    """Read-only compatibility result; publication rechecks after preparation.

    :param can_publish: True when the reviewed draft passes the current publication checks. Publication rechecks the dependencies before it makes the version available.
    :type can_publish: bool
    :param draft_revision: Current revision of the shared draft. Use this value when submitting a save or publish request.
    :type draft_revision: int
    :param blockers: Issues to resolve before publishing. Each entry identifies the affected automation when available and explains the change it needs.
    :type blockers: List[ConfigurationBlocker]
    :param dependencies: Configured capabilities considered during publication. Use each ID and version to build the dependency_versions map for the publish request.
    :type dependencies: List[ConfigurationDependency]
    """

    can_publish: bool = Field(
        description="True when the reviewed draft passes the current publication checks. Publication rechecks the dependencies before it makes the version available."
    )
    draft_revision: int = Field(
        description="Current revision of the shared draft. Use this value when submitting a save or publish request."
    )
    blockers: List[ConfigurationBlocker] = Field(
        description="Issues to resolve before publishing. Each entry identifies the affected automation when available and explains the change it needs."
    )
    dependencies: List[ConfigurationDependency] = Field(
        description="Configured capabilities considered during publication. Use each ID and version to build the dependency_versions map for the publish request."
    )
