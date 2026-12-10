from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AutotaskLoadAdditionalDataConfig(BaseModel):
    """Retain legacy mapping-file configuration without consuming it.

    :param file_name: Name of the mapping workbook in the retained legacy configuration.
    :type file_name: str
    :param sheet_names: Worksheet names recorded in the retained legacy mapping configuration.
    :type sheet_names: List[str]
    """

    file_name: str = Field(
        description="Name of the mapping workbook in the retained legacy configuration."
    )
    sheet_names: List[str] = Field(
        description="Worksheet names recorded in the retained legacy mapping configuration."
    )
