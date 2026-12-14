from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .configuration_publication_status import ConfigurationPublicationStatus
from .strategy_configuration import StrategyConfiguration
from .configuration_publisher import ConfigurationPublisher


class StrategyConfigurationState(BaseModel):
    """Published and optional draft workflow settings.

    :param published_version: Number of the currently published configuration version.
    :type published_version: int
    :param draft_revision: Current edit revision of the shared configuration. Use it as expected_draft_revision to protect the version you reviewed.
    :type draft_revision: int
    :param has_draft: True when this automation has saved draft settings available to inspect or publish.
    :type has_draft: bool
    :param is_dirty: True when the saved draft differs from the live configuration.
    :type is_dirty: bool
    :param publication: Recorded progress and outcome for the publication attempt, when one exists.
    :type publication: ConfigurationPublicationStatus
    :param published: Workflow settings saved independently of the live identity.
    :type published: StrategyConfiguration
    :param draft: Shared, editable configuration awaiting publication. Null when there is no saved draft.
    :type draft: StrategyConfiguration
    :param published_draft_revision: Draft revision that produced the currently published settings, when the revision history records it., defaults to None
    :type published_draft_revision: int, optional
    :param is_enabled: Whether this automation is enabled to accept live runs., defaults to None
    :type is_enabled: bool, optional
    :param draft_saved_by: Organization member who last saved the shared draft, when their identity is available., defaults to None
    :type draft_saved_by: ConfigurationPublisher, optional
    :param draft_saved_at: Last modification time of the current shared draft; null when no draft exists., defaults to None
    :type draft_saved_at: str, optional
    """

    published_version: Optional[int] = Field(
        description="Number of the currently published configuration version."
    )
    draft_revision: int = Field(
        description="Current edit revision of the shared configuration. Use it as expected_draft_revision to protect the version you reviewed."
    )
    has_draft: bool = Field(
        description="True when this automation has saved draft settings available to inspect or publish."
    )
    is_dirty: bool = Field(
        description="True when the saved draft differs from the live configuration."
    )
    publication: Optional[ConfigurationPublicationStatus] = Field(
        description="Recorded progress and outcome for the publication attempt, when one exists."
    )
    published: StrategyConfiguration = Field(
        description="Workflow settings saved independently of the live identity."
    )
    draft: StrategyConfiguration | None = Field(
        description="Shared, editable configuration awaiting publication. Null when there is no saved draft."
    )
    published_draft_revision: Optional[int] = Field(
        default=None,
        description="Draft revision that produced the currently published settings, when the revision history records it.",
    )
    is_enabled: Optional[bool] = Field(
        default=None,
        description="Whether this automation is enabled to accept live runs.",
    )
    draft_saved_by: Optional[ConfigurationPublisher] = Field(
        default=None,
        description="Organization member who last saved the shared draft, when their identity is available.",
    )
    draft_saved_at: Optional[str] = Field(
        default=None,
        description="Last modification time of the current shared draft; null when no draft exists.",
    )
