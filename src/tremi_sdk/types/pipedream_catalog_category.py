from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class PipedreamCatalogCategory(BaseModel):
    """PipedreamCatalogCategory

    :param id: Pipedream identifier for this app category.
    :type id: str
    :param name: Display name used to identify the selected resource to a person.
    :type name: str
    """

    id: str = Field(description="Pipedream identifier for this app category.")
    name: str = Field(
        description="Display name used to identify the selected resource to a person."
    )
