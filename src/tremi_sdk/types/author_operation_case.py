from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .trigger_enum import TriggerEnum
from .page_context import PageContext
from .author_automation import AuthorAutomation
from .author_intent import AuthorIntent
from .author_interactions import AuthorInteractions


class AuthorOperationCase(BaseModel):
    """Author a reviewable native draft or refine the current working state.

    :param trigger: * `automatic` - automatic * `explicit` - explicit
    :type trigger: TriggerEnum
    :param page_context: Ordered request-local observations with an optional explicitly active page., defaults to None
    :type page_context: PageContext, optional
    :param automation_context: Persisted identity and current unsaved working state., defaults to None
    :type automation_context: AuthorAutomation, optional
    :param user_intent: Requested new workflow or authorized edit.
    :type user_intent: AuthorIntent
    :param interaction_context: Authorized selections and previous user decisions in review order., defaults to None
    :type interaction_context: AuthorInteractions, optional
    """

    trigger: TriggerEnum = Field(
        description="* `automatic` - automatic * `explicit` - explicit"
    )
    page_context: Optional[PageContext] = Field(
        default=None,
        description="Ordered request-local observations with an optional explicitly active page.",
    )
    automation_context: Optional[AuthorAutomation] = Field(
        default=None,
        description="Persisted identity and current unsaved working state.",
    )
    user_intent: AuthorIntent = Field(
        description="Requested new workflow or authorized edit."
    )
    interaction_context: Optional[AuthorInteractions] = Field(
        default=None,
        description="Authorized selections and previous user decisions in review order.",
    )
