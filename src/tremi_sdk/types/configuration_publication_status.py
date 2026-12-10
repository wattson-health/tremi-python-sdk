from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .configuration_publication_status_status_enum import (
    ConfigurationPublicationStatusStatusEnum,
)


class ConfigurationPublicationStatus(BaseModel):
    """Safe progress for candidate preparation and atomic publication.

    :param id: UUID of the publication attempt. It identifies the attempt even while the new version is still being prepared.
    :type id: str
    :param status: * `preparing` - preparing * `prepared` - prepared * `published` - published * `superseded` - superseded * `failed` - failed * `cleaned` - cleaned
    :type status: ConfigurationPublicationStatusStatusEnum
    :param expected_draft_revision: Draft revision the caller asked this publication attempt to publish., defaults to None
    :type expected_draft_revision: int, optional
    :param error_code: Machine-readable reason the publication attempt could not finish, when recorded.
    :type error_code: str
    :param error_message: Explanation of the publication error that can be shown to the person resolving it.
    :type error_message: str
    """

    id: str = Field(
        description="UUID of the publication attempt. It identifies the attempt even while the new version is still being prepared."
    )
    status: ConfigurationPublicationStatusStatusEnum = Field(
        description="* `preparing` - preparing * `prepared` - prepared * `published` - published * `superseded` - superseded * `failed` - failed * `cleaned` - cleaned"
    )
    expected_draft_revision: Optional[int] = Field(
        default=None,
        description="Draft revision the caller asked this publication attempt to publish.",
    )
    error_code: str = Field(
        description="Machine-readable reason the publication attempt could not finish, when recorded."
    )
    error_message: str = Field(
        description="Explanation of the publication error that can be shown to the person resolving it."
    )
