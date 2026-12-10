from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .strategy_input_type_enum import StrategyInputTypeEnum

StrategyInputSchemaContactField = typing.Union[
    typing.Literal["first_name", "last_name", "birth_date"], typing.Any
]


class StrategyInputSchema(BaseModel):
    """Declare one typed value that must or may be supplied to a run. Fields: key: Stable identifier used in ``{{key}}`` interpolation tokens. label: Human-readable name for authoring and run-creation interfaces. description: Optional guidance explaining what the caller should provide. type: Validation and normalization type for submitted values. required: Whether every run must provide this input. default: Canonical fallback used only for an optional input. choices: Allowed values for an ``enum`` input; empty for all other types. sensitive: Whether presentation and logging layers should redact the value. contact_field: Optional contact attribute used to prefill interactive run forms. This is a UI hint; execution still receives explicit typed inputs.

    :param key: Stable identifier used in `{{key}}` interpolation tokens.
    :type key: str
    :param label: Human-readable name shown beside this resource or choice.
    :type label: str
    :param description: Human-readable explanation displayed with this resource in the catalog or dashboard., defaults to None
    :type description: str, optional
    :param type: Supported types for values supplied when a Strategy run is created. The type controls payload validation and canonical serialization before an input is exposed to prompts, outbound content, and Retell dynamic variables.
    :type type: StrategyInputTypeEnum
    :param required: Whether the user must supply this input or property to finish setup or execution., defaults to None
    :type required: bool, optional
    :param default: Canonical fallback used only for an optional input., defaults to None
    :type default: Any, optional
    :param choices: Allowed values when the field or input uses a fixed set of options., defaults to None
    :type choices: List[str], optional
    :param sensitive: Whether the value is marked for masking in applicable views., defaults to None
    :type sensitive: bool, optional
    :param contact_field: Contact attribute used when matching or displaying the recipient., defaults to None
    :type contact_field: StrategyInputSchemaContactField, optional
    """

    key: str = Field(
        description="Stable identifier used in `{{key}}` interpolation tokens."
    )
    label: str = Field(
        description="Human-readable name shown beside this resource or choice."
    )
    description: Optional[str] = Field(
        default=None,
        description="Human-readable explanation displayed with this resource in the catalog or dashboard.",
    )
    type: StrategyInputTypeEnum = Field(
        description="Supported types for values supplied when a Strategy run is created. The type controls payload validation and canonical serialization before an input is exposed to prompts, outbound content, and Retell dynamic variables."
    )
    required: Optional[bool] = Field(
        default=None,
        description="Whether the user must supply this input or property to finish setup or execution.",
    )
    default: Optional[Any] = Field(
        default=None, description="Canonical fallback used only for an optional input."
    )
    choices: Optional[List[str]] = Field(
        default=None,
        description="Allowed values when the field or input uses a fixed set of options.",
    )
    sensitive: Optional[bool] = Field(
        default=None,
        description="Whether the value is marked for masking in applicable views.",
    )
    contact_field: Optional[StrategyInputSchemaContactField] = Field(
        default=None,
        description="Contact attribute used when matching or displaying the recipient.",
    )
