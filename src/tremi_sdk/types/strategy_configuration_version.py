from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .configuration_publisher import ConfigurationPublisher
from .strategy_configuration import StrategyConfiguration


class StrategyConfigurationVersion(BaseModel):
    """Read an immutable snapshot without rerunning current authoring validation.

    :param version: Version number of the selected configuration, component, or recipe.
    :type version: int
    :param published_at: Time this numbered configuration version became published.
    :type published_at: str
    :param published_by: Organization member credited with publishing this version, when that identity is available., defaults to None
    :type published_by: ConfigurationPublisher, optional
    :param configuration: Workflow settings saved independently of the live identity.
    :type configuration: StrategyConfiguration
    """

    version: int = Field(
        description="Version number of the selected configuration, component, or recipe."
    )
    published_at: str = Field(
        description="Time this numbered configuration version became published."
    )
    published_by: Optional[ConfigurationPublisher] = Field(
        default=None,
        description="Organization member credited with publishing this version, when that identity is available.",
    )
    configuration: StrategyConfiguration = Field(
        description="Workflow settings saved independently of the live identity."
    )
