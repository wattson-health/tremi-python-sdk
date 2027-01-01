from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .existing_edit_edit_enum import ExistingEditEditEnum


class ExistingEdit(BaseModel):
    """A refinement is pinned to one existing step or action.

    :param edit: edit
    :type edit: ExistingEditEditEnum
    :param key: Exact selected step or action key.
    :type key: str
    """

    edit: ExistingEditEditEnum
    key: str = Field(description="Exact selected step or action key.")
