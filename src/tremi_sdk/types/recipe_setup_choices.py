from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from .utils.base_model import BaseModel
from .existing_resource_choice import ExistingResourceChoice
from .create_resource_choice import CreateResourceChoice
from .later_resource_choice import LaterResourceChoice


# fernMode variant type for a shared-component member of RecipeSetupChoicesResourcesValue
class RecipeSetupChoicesResourcesValue_Existing(ExistingResourceChoice):
    pass


# fernMode variant type for a shared-component member of RecipeSetupChoicesResourcesValue
class RecipeSetupChoicesResourcesValue_Create(CreateResourceChoice):
    pass


# fernMode variant type for a shared-component member of RecipeSetupChoicesResourcesValue
class RecipeSetupChoicesResourcesValue_Later(LaterResourceChoice):
    pass


# Union type for RecipeSetupChoicesResourcesValue
# Pydantic will attempt to validate against each type in order
RecipeSetupChoicesResourcesValue = Union[
    ExistingResourceChoice, CreateResourceChoice, LaterResourceChoice
]
# TypeAdapter for runtime validation of RecipeSetupChoicesResourcesValue
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

RecipeSetupChoicesResourcesValue_adapter = TypeAdapter(RecipeSetupChoicesResourcesValue)


class RecipeSetupChoices(BaseModel):
    """Optional setup answers accepted by recipe preparation and explicit copy.

    :param resources: Declared resources required to complete setup or run the automation., defaults to None
    :type resources: Dict[str, RecipeSetupChoicesResourcesValue], optional
    :param input_values: Values to fill into the recipe's declared automation inputs., defaults to None
    :type input_values: Dict[str, Any], optional
    """

    resources: Optional[Dict[str, RecipeSetupChoicesResourcesValue]] = Field(
        default=None,
        description="Declared resources required to complete setup or run the automation.",
    )
    input_values: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Values to fill into the recipe's declared automation inputs.",
    )
