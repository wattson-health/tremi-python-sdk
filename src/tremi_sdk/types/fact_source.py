from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

FactSourceType = typing.Union[typing.Literal["fact"], typing.Any]


class FactSource(BaseModel):
    """A supplied fact, distinct from page observations.

    :param type: Supplied business fact.
    :type type: FactSourceType
    :param key: Exact request-local fact key.
    :type key: str
    """

    type: FactSourceType = Field(default="fact", description="Supplied business fact.")
    key: str = Field(description="Exact request-local fact key.")
