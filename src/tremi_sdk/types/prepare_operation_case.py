from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .trigger_enum import TriggerEnum
from .page_context import PageContext
from .author_intent import AuthorIntent
from .prepare_interactions import PrepareInteractions


class PrepareOperationCase(BaseModel):
    """Prepare reviewed text within the user-selected evidence boundary.

    :param trigger: * `automatic` - automatic * `explicit` - explicit
    :type trigger: TriggerEnum
    :param page_context: Ordered request-local observations with an optional explicitly active page., defaults to None
    :type page_context: PageContext, optional
    :param user_intent: Requested new workflow or authorized edit.
    :type user_intent: AuthorIntent
    :param interaction_context: Exact edited or selected text and optional destination., defaults to None
    :type interaction_context: PrepareInteractions, optional
    """

    trigger: TriggerEnum = Field(
        description="* `automatic` - automatic * `explicit` - explicit"
    )
    page_context: Optional[PageContext] = Field(
        default=None,
        description="Ordered request-local observations with an optional explicitly active page.",
    )
    user_intent: AuthorIntent = Field(
        description="Requested new workflow or authorized edit."
    )
    interaction_context: Optional[PrepareInteractions] = Field(
        default=None,
        description="Exact edited or selected text and optional destination.",
    )
