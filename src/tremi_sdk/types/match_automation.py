from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .field_definition import FieldDefinition


class MatchAutomation(BaseModel):
    """One pinned published form or explicitly supplied unsaved fields.

    :param fields: Unsaved input definitions, in form order. Omit when using a saved automation., defaults to None
    :type fields: List[FieldDefinition], optional
    :param automation_id: Resolve published run-form inputs from this automation instead of supplying fields., defaults to None
    :type automation_id: str, optional
    :param published_version: Require this exact publication of automation_id. A changed publication returns stale_revision., defaults to None
    :type published_version: int, optional
    :param input_keys: Distinct published keys in match order. Supply with automation_id and published_version to choose the requested fields., defaults to None
    :type input_keys: List[str], optional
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
    input_keys: Optional[List[str]] = Field(
        default=None,
        description="Distinct published keys in match order. Supply with automation_id and published_version to choose the requested fields.",
    )
