from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .autotask_task_note_config import AutotaskTaskNoteConfig
from .autotask_create_ticket_config import AutotaskCreateTicketConfig
from .autotask_load_additional_data_config import AutotaskLoadAdditionalDataConfig


class ApiConfigValidator(BaseModel):
    """Validate the Strategy copy of the accepted Autotask API configuration.

    :param create_task_note_from_retell_chat: Legacy chat-to-task-note settings retained for existing Autotask integrations., defaults to None
    :type create_task_note_from_retell_chat: AutotaskTaskNoteConfig, optional
    :param create_ticket: Connection-level defaults and mapping rules for the Autotask ticket action., defaults to None
    :type create_ticket: AutotaskCreateTicketConfig, optional
    :param load_additional_data: Legacy mapping-file settings retained for compatibility with existing connection data., defaults to None
    :type load_additional_data: AutotaskLoadAdditionalDataConfig, optional
    """

    create_task_note_from_retell_chat: Optional[AutotaskTaskNoteConfig] = Field(
        default=None,
        description="Legacy chat-to-task-note settings retained for existing Autotask integrations.",
    )
    create_ticket: Optional[AutotaskCreateTicketConfig] = Field(
        default=None,
        description="Connection-level defaults and mapping rules for the Autotask ticket action.",
    )
    load_additional_data: Optional[AutotaskLoadAdditionalDataConfig] = Field(
        default=None,
        description="Legacy mapping-file settings retained for compatibility with existing connection data.",
    )
