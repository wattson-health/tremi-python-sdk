from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .configuration_blocker import ConfigurationBlocker
from .strategy_validation_warning import StrategyValidationWarning
from .configuration_dependency import ConfigurationDependency


class ConfigurationPreflight(BaseModel):
    """Read-only compatibility result; publication rechecks after preparation.

    :param can_publish: True when the reviewed draft passes the current publication checks. Publication rechecks the dependencies before it makes the version available.
    :type can_publish: bool
    :param draft_revision: Current revision of the shared draft. Use this value when submitting a save or publish request.
    :type draft_revision: int
    :param blockers: Issues to resolve before publishing. Each entry identifies the affected automation when available and explains the change it needs.
    :type blockers: List[ConfigurationBlocker]
    :param warnings: Local workflow findings. Blocking warnings also appear in blockers.
    :type warnings: List[StrategyValidationWarning]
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
    warnings: List[StrategyValidationWarning] = Field(
        description="Local workflow findings. Blocking warnings also appear in blockers."
    )
    dependencies: List[ConfigurationDependency] = Field(
        description="Configured capabilities considered during publication. Use each ID and version to build the dependency_versions map for the publish request."
    )
