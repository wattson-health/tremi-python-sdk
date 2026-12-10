from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .draft_setup_resource import DraftSetupResource
from .recipe_input_field import RecipeInputField
from .resolved_setup_reference import ResolvedSetupReference


class StrategyDraftSetupSchema(BaseModel):
    """Saved setup independent of a live recipe record. input_accounts records which recipient account supplied each literal answer, so changing accounts invalidates selections even after a partial save.

    :param resources: Declared resources required to complete setup or run the automation., defaults to None
    :type resources: List[DraftSetupResource], optional
    :param input_fields: Definitions of editable input values available before saving the resource., defaults to None
    :type input_fields: List[RecipeInputField], optional
    :param input_values: Values to fill into the recipe's declared automation inputs., defaults to None
    :type input_values: Dict[str, Any], optional
    :param input_accounts: Provider account selections required by this component., defaults to None
    :type input_accounts: Dict[str, str], optional
    :param resolved_references: Resource bindings already resolved against this organization's eligible setup choices., defaults to None
    :type resolved_references: List[ResolvedSetupReference], optional
    """

    resources: Optional[List[DraftSetupResource]] = Field(
        default=None,
        description="Declared resources required to complete setup or run the automation.",
    )
    input_fields: Optional[List[RecipeInputField]] = Field(
        default=None,
        description="Definitions of editable input values available before saving the resource.",
    )
    input_values: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Values to fill into the recipe's declared automation inputs.",
    )
    input_accounts: Optional[Dict[str, str]] = Field(
        default=None,
        description="Provider account selections required by this component.",
    )
    resolved_references: Optional[List[ResolvedSetupReference]] = Field(
        default=None,
        description="Resource bindings already resolved against this organization's eligible setup choices.",
    )
