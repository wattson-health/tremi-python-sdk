from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class AutotaskTaskNoteConfig(BaseModel):
    """Retain legacy follow-up settings for connection compatibility.

    :param retell_n_retry_limit: Legacy maximum extra follow-up attempts associated with a task note. Supply a nonnegative integer or null., defaults to None
    :type retell_n_retry_limit: int, optional
    :param retell_n_retry_delay_days: Legacy wait in days between task-note follow-ups. Supply a positive integer or null., defaults to None
    :type retell_n_retry_delay_days: int, optional
    """

    retell_n_retry_limit: Optional[int] = Field(
        default=None,
        description="Legacy maximum extra follow-up attempts associated with a task note. Supply a nonnegative integer or null.",
    )
    retell_n_retry_delay_days: Optional[int] = Field(
        default=None,
        description="Legacy wait in days between task-note follow-ups. Supply a positive integer or null.",
    )
