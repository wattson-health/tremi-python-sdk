from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class RecipeSetupIssue(BaseModel):
    """An actionable, credential-free setup reminder.

    :param key: Stable machine-readable key referenced by related configuration or lookups.
    :type key: str
    :param label: Human-readable name shown beside this resource or choice.
    :type label: str
    :param message: Explanation or message text associated with the enclosing rule, result or transport.
    :type message: str
    """

    key: str = Field(
        description="Stable machine-readable key referenced by related configuration or lookups."
    )
    label: str = Field(
        description="Human-readable name shown beside this resource or choice."
    )
    message: str = Field(
        description="Explanation or message text associated with the enclosing rule, result or transport."
    )
