from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

AddEditEdit = typing.Union[typing.Literal["add"], typing.Any]


class AddEdit(BaseModel):
    """An addition does not identify an existing step or action.

    :param edit: Add a new step or action.
    :type edit: AddEditEdit
    """

    edit: AddEditEdit = Field(default="add", description="Add a new step or action.")
