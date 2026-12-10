from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ConfigurationDependency(BaseModel):
    """A safe publication dependency and its reviewed version.

    :param id: UUID of the configured capability. Use this as a key in dependency_versions.
    :type id: str
    :param name: Display name of the configured capability so a reviewer can identify the dependency.
    :type name: str
    :param version: Version of this configured capability at the time of the check. Pair it with its UUID in dependency_versions.
    :type version: int
    """

    id: str = Field(
        description="UUID of the configured capability. Use this as a key in dependency_versions."
    )
    name: str = Field(
        description="Display name of the configured capability so a reviewer can identify the dependency."
    )
    version: int = Field(
        description="Version of this configured capability at the time of the check. Pair it with its UUID in dependency_versions."
    )
