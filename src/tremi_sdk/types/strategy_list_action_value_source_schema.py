from __future__ import annotations
import typing
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .strategy_information_action_value_source_schema import (
    StrategyInformationActionValueSourceSchema,
)
from .strategy_run_input_action_value_source_schema import (
    StrategyRunInputActionValueSourceSchema,
)
from .strategy_workflow_detail_url_action_value_source_schema import (
    StrategyWorkflowDetailUrlActionValueSourceSchema,
)
from .strategy_workflow_context_value_source_schema import (
    StrategyWorkflowContextValueSourceSchema,
)
from .strategy_literal_action_value_source_schema import (
    StrategyLiteralActionValueSourceSchema,
)
from .strategy_template_action_value_source_schema import (
    StrategyTemplateActionValueSourceSchema,
)
from .strategy_json_template_action_value_source_schema import (
    StrategyJsonTemplateActionValueSourceSchema,
)
from .strategy_analysis_parameter_action_value_source_schema import (
    StrategyAnalysisParameterActionValueSourceSchema,
)
from .strategy_merged_analysis_parameter_action_value_source_schema import (
    StrategyMergedAnalysisParameterActionValueSourceSchema,
)
from .strategy_computed_parameter_action_value_source_schema import (
    StrategyComputedParameterActionValueSourceSchema,
)
from .strategy_action_result_value_source_schema import (
    StrategyActionResultValueSourceSchema,
)
from .strategy_first_available_action_value_source_schema import (
    StrategyFirstAvailableActionValueSourceSchema,
)

StrategyListActionValueSourceSchemaType = typing.Union[
    typing.Literal["list"], typing.Any
]


# fernMode variant type for a shared-component member of StrategyListActionValueSourceSchemaItemsItem
class StrategyListActionValueSourceSchemaItemsItem_Information(
    StrategyInformationActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyListActionValueSourceSchemaItemsItem
class StrategyListActionValueSourceSchemaItemsItem_RunInput(
    StrategyRunInputActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyListActionValueSourceSchemaItemsItem
class StrategyListActionValueSourceSchemaItemsItem_WorkflowDetailUrl(
    StrategyWorkflowDetailUrlActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyListActionValueSourceSchemaItemsItem
class StrategyListActionValueSourceSchemaItemsItem_WorkflowContext(
    StrategyWorkflowContextValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyListActionValueSourceSchemaItemsItem
class StrategyListActionValueSourceSchemaItemsItem_Literal(
    StrategyLiteralActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyListActionValueSourceSchemaItemsItem
class StrategyListActionValueSourceSchemaItemsItem_Template(
    StrategyTemplateActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyListActionValueSourceSchemaItemsItem
class StrategyListActionValueSourceSchemaItemsItem_JsonTemplate(
    StrategyJsonTemplateActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyListActionValueSourceSchemaItemsItem
class StrategyListActionValueSourceSchemaItemsItem_AnalysisParameter(
    StrategyAnalysisParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyListActionValueSourceSchemaItemsItem
class StrategyListActionValueSourceSchemaItemsItem_MergedAnalysisParameter(
    StrategyMergedAnalysisParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyListActionValueSourceSchemaItemsItem
class StrategyListActionValueSourceSchemaItemsItem_ComputedParameter(
    StrategyComputedParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyListActionValueSourceSchemaItemsItem
class StrategyListActionValueSourceSchemaItemsItem_ActionResult(
    StrategyActionResultValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyListActionValueSourceSchemaItemsItem
class StrategyListActionValueSourceSchemaItemsItem_FirstAvailable(
    StrategyFirstAvailableActionValueSourceSchema
):
    pass


# Union type for StrategyListActionValueSourceSchemaItemsItem
# Pydantic will attempt to validate against each type in order
StrategyListActionValueSourceSchemaItemsItem = Union[
    StrategyInformationActionValueSourceSchema,
    StrategyRunInputActionValueSourceSchema,
    StrategyWorkflowDetailUrlActionValueSourceSchema,
    StrategyWorkflowContextValueSourceSchema,
    StrategyLiteralActionValueSourceSchema,
    StrategyTemplateActionValueSourceSchema,
    StrategyJsonTemplateActionValueSourceSchema,
    StrategyAnalysisParameterActionValueSourceSchema,
    StrategyMergedAnalysisParameterActionValueSourceSchema,
    StrategyComputedParameterActionValueSourceSchema,
    StrategyActionResultValueSourceSchema,
    StrategyFirstAvailableActionValueSourceSchema,
]
# TypeAdapter for runtime validation of StrategyListActionValueSourceSchemaItemsItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

StrategyListActionValueSourceSchemaItemsItem_adapter = TypeAdapter(
    StrategyListActionValueSourceSchemaItemsItem
)


class StrategyListActionValueSourceSchema(BaseModel):
    """Build an ordered array from independently resolved scalar sources. Items use ordinary sources or ordered fallbacks; nested lists are excluded. Runtime resolution rejects arrays and objects returned by an item source.

    :param type: Discriminator that selects which fields apply to this definition., defaults to None
    :type type: StrategyListActionValueSourceSchemaType, optional
    :param items: Ordered entries included in this list or collection.
    :type items: List[StrategyListActionValueSourceSchemaItemsItem]
    """

    type: Optional[StrategyListActionValueSourceSchemaType] = Field(
        default=None,
        description="Discriminator that selects which fields apply to this definition.",
    )
    items: List[StrategyListActionValueSourceSchemaItemsItem] = Field(
        description="Ordered entries included in this list or collection."
    )
