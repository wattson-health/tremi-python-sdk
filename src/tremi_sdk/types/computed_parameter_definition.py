from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .computed_parameter_definition_type_enum import ComputedParameterDefinitionTypeEnum


class ComputedParameterDefinition(BaseModel):
    """One JSONata expression and its reviewer-editable output contract. Keys identify outputs across action references. Output schemas constrain values without fetching external schema resources. Null is allowed unless the optional JSON Schema excludes it.

    :param key: Stable machine-readable key referenced by related configuration or lookups.
    :type key: str
    :param display_name: User-facing label for this field or resource., defaults to None
    :type display_name: str, optional
    :param description: Human-readable explanation displayed with this resource in the catalog or dashboard., defaults to None
    :type description: str, optional
    :param type: type, defaults to None
    :type type: ComputedParameterDefinitionTypeEnum, optional
    :param expression: Formula that computes the output from the configured input sources.
    :type expression: str
    :param output_schema: Description of the data shape produced by the provider component., defaults to None
    :type output_schema: Dict[str, Any], optional
    """

    key: str = Field(
        description="Stable machine-readable key referenced by related configuration or lookups."
    )
    display_name: Optional[str] = Field(
        default=None, description="User-facing label for this field or resource."
    )
    description: Optional[str] = Field(
        default=None,
        description="Human-readable explanation displayed with this resource in the catalog or dashboard.",
    )
    type: Optional[ComputedParameterDefinitionTypeEnum] = Field(default=None)
    expression: str = Field(
        description="Formula that computes the output from the configured input sources."
    )
    output_schema: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Description of the data shape produced by the provider component.",
    )
