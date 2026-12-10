from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .auth_type_enum import AuthTypeEnum


class PipedreamCatalogApp(BaseModel):
    """PipedreamCatalogApp

    :param id: Pipedream app ID. Use its name_slug when the Connect request asks for an app key., defaults to None
    :type id: str, optional
    :param name: Display name used to identify the selected resource to a person.
    :type name: str
    :param name_slug: Provider catalog identifier used to select or link to this app.
    :type name_slug: str
    :param img_src: URL of artwork displayed with the recipe, when supplied.
    :type img_src: str
    :param auth_type: * `oauth` - oauth * `keys` - keys
    :type auth_type: AuthTypeEnum
    :param categories: Catalog categories available for browsing provider apps., defaults to None
    :type categories: List[str], optional
    :param featured_weight: Relative ordering weight for recipes featured in the catalog., defaults to None
    :type featured_weight: float, optional
    """

    id: Optional[str] = Field(
        default=None,
        description="Pipedream app ID. Use its name_slug when the Connect request asks for an app key.",
    )
    name: str = Field(
        description="Display name used to identify the selected resource to a person."
    )
    name_slug: str = Field(
        description="Provider catalog identifier used to select or link to this app."
    )
    img_src: str = Field(
        description="URL of artwork displayed with the recipe, when supplied."
    )
    auth_type: AuthTypeEnum = Field(description="* `oauth` - oauth * `keys` - keys")
    categories: Optional[List[str]] = Field(
        default=None,
        description="Catalog categories available for browsing provider apps.",
    )
    featured_weight: Optional[float] = Field(
        default=None,
        description="Relative ordering weight for recipes featured in the catalog.",
    )
