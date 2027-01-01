from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .input_value_source import InputValueSource
from .analysis_value_source import AnalysisValueSource
from .literal_value_source import LiteralValueSource
from .template_value_source import TemplateValueSource


# fernMode variant type for a shared-component member of ActionMappingValue
class ActionMappingValue_RunInput(InputValueSource):
    pass


# fernMode variant type for a shared-component member of ActionMappingValue
class ActionMappingValue_AnalysisParameter(AnalysisValueSource):
    pass


# fernMode variant type for a shared-component member of ActionMappingValue
class ActionMappingValue_Literal(LiteralValueSource):
    pass


# fernMode variant type for a shared-component member of ActionMappingValue
class ActionMappingValue_Template(TemplateValueSource):
    pass


# Union type for ActionMappingValue
# Pydantic will attempt to validate against each type in order
ActionMappingValue = Union[
    InputValueSource, AnalysisValueSource, LiteralValueSource, TemplateValueSource
]
# TypeAdapter for runtime validation of ActionMappingValue
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ActionMappingValue_adapter = TypeAdapter(ActionMappingValue)


class ActionMapping(BaseModel):
    """Set one native mapping or remove it with a null source.

    :param key: Key of the changed action field.
    :type key: str
    :param value: Typed value source or null to clear this mapping.
    :type value: ActionMappingValue
    """

    key: str = Field(description="Key of the changed action field.")
    value: Optional[ActionMappingValue] = Field(
        description="Typed value source or null to clear this mapping."
    )
