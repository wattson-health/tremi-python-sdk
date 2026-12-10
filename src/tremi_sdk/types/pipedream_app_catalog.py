from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .pipedream_catalog_app import PipedreamCatalogApp
from .pipedream_catalog_category import PipedreamCatalogCategory


class PipedreamAppCatalog(BaseModel):
    """PipedreamAppCatalog

    :param apps: Available provider apps for this page or discovery result.
    :type apps: List[PipedreamCatalogApp]
    :param categories: Catalog categories available for browsing provider apps.
    :type categories: List[PipedreamCatalogCategory]
    :param fetched_at: Time the displayed provider or configuration information was retrieved.
    :type fetched_at: str
    """

    apps: List[PipedreamCatalogApp] = Field(
        description="Available provider apps for this page or discovery result."
    )
    categories: List[PipedreamCatalogCategory] = Field(
        description="Catalog categories available for browsing provider apps."
    )
    fetched_at: str = Field(
        description="Time the displayed provider or configuration information was retrieved."
    )
