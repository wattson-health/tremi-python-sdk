from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

TemplateValueSourceType = typing.Union[typing.Literal["template"], typing.Any]


class TemplateValueSource(BaseModel):
    """Use one approved native template.

    :param type: Use a reusable text template.
    :type type: TemplateValueSourceType
    :param template: Template text with approved placeholders.
    :type template: str
    """

    type: TemplateValueSourceType = Field(
        default="template", description="Use a reusable text template."
    )
    template: str = Field(description="Template text with approved placeholders.")
