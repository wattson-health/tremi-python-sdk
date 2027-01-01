from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .source_reference import SourceReference


class ConfirmedSource(BaseModel):
    """A stored relationship that the host resolved to one exact offered source.

    :param key: Input key confirmed in this relationship.
    :type key: str
    :param source: A field or supplied fact as the source of a form input.
    :type source: SourceReference
    :param relationship: Saved relationship key on the authorized automation.
    :type relationship: str
    :param saved_ref: Durable observation identity recorded in the relationship.
    :type saved_ref: str
    """

    key: str = Field(description="Input key confirmed in this relationship.")
    source: SourceReference = Field(
        description="A field or supplied fact as the source of a form input."
    )
    relationship: str = Field(
        description="Saved relationship key on the authorized automation."
    )
    saved_ref: str = Field(
        description="Durable observation identity recorded in the relationship."
    )
