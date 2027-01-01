from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .field_definition import FieldDefinition


class PopulationAutomation(BaseModel):
    """Authorized published form or locally declared unsaved inputs.

    :param fields: Unsaved input definitions, in form order. Omit when using a saved automation., defaults to None
    :type fields: List[FieldDefinition], optional
    :param automation_id: Resolve published run-form inputs from this automation instead of supplying fields., defaults to None
    :type automation_id: str, optional
    :param published_version: Require this exact publication of automation_id. A changed publication returns stale_revision., defaults to None
    :type published_version: int, optional
    """

    fields: Optional[List[FieldDefinition]] = Field(
        default=None,
        description="Unsaved input definitions, in form order. Omit when using a saved automation.",
    )
    automation_id: Optional[str] = Field(
        default=None,
        description="Resolve published run-form inputs from this automation instead of supplying fields.",
    )
    published_version: Optional[int] = Field(
        default=None,
        description="Require this exact publication of automation_id. A changed publication returns stale_revision.",
    )
