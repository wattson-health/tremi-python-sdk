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
from .strategy_literal_action_value_source_schema import (
    StrategyLiteralActionValueSourceSchema,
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

StrategyFirstAvailableInformationBindingSchemaType = typing.Union[
    typing.Literal["first_available"], typing.Any
]


# fernMode variant type for a shared-component member of StrategyFirstAvailableInformationBindingSchemaSourcesItem
class StrategyFirstAvailableInformationBindingSchemaSourcesItem_RunInput(
    StrategyRunInputActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyFirstAvailableInformationBindingSchemaSourcesItem
class StrategyFirstAvailableInformationBindingSchemaSourcesItem_WorkflowDetailUrl(
    StrategyWorkflowDetailUrlActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyFirstAvailableInformationBindingSchemaSourcesItem
class StrategyFirstAvailableInformationBindingSchemaSourcesItem_WorkflowContext(
    StrategyWorkflowContextValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyFirstAvailableInformationBindingSchemaSourcesItem
class StrategyFirstAvailableInformationBindingSchemaSourcesItem_AnalysisParameter(
    StrategyAnalysisParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyFirstAvailableInformationBindingSchemaSourcesItem
class StrategyFirstAvailableInformationBindingSchemaSourcesItem_MergedAnalysisParameter(
    StrategyMergedAnalysisParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyFirstAvailableInformationBindingSchemaSourcesItem
class StrategyFirstAvailableInformationBindingSchemaSourcesItem_ComputedParameter(
    StrategyComputedParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyFirstAvailableInformationBindingSchemaSourcesItem
class StrategyFirstAvailableInformationBindingSchemaSourcesItem_ActionResult(
    StrategyActionResultValueSourceSchema
):
    pass


# Union type for StrategyFirstAvailableInformationBindingSchemaSourcesItem
# Pydantic will attempt to validate against each type in order
StrategyFirstAvailableInformationBindingSchemaSourcesItem = Union[
    StrategyRunInputActionValueSourceSchema,
    StrategyWorkflowDetailUrlActionValueSourceSchema,
    StrategyWorkflowContextValueSourceSchema,
    StrategyAnalysisParameterActionValueSourceSchema,
    StrategyMergedAnalysisParameterActionValueSourceSchema,
    StrategyComputedParameterActionValueSourceSchema,
    StrategyActionResultValueSourceSchema,
]
# TypeAdapter for runtime validation of StrategyFirstAvailableInformationBindingSchemaSourcesItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

StrategyFirstAvailableInformationBindingSchemaSourcesItem_adapter = TypeAdapter(
    StrategyFirstAvailableInformationBindingSchemaSourcesItem
)


class StrategyFirstAvailableInformationBindingSchema(BaseModel):
    """Resolve inserted information from ordered sources and an optional default. Candidates cannot contain templates, lists, or nested fallback chains. A null default means no default; a literal object can explicitly supply null.

    :param type: Discriminator that selects which fields apply to this definition., defaults to None
    :type type: StrategyFirstAvailableInformationBindingSchemaType, optional
    :param sources: Value sources evaluated in the order declared by the configuration.
    :type sources: List[StrategyFirstAvailableInformationBindingSchemaSourcesItem]
    :param default: Value used when the caller or configured user leaves this field unset., defaults to None
    :type default: StrategyLiteralActionValueSourceSchema, optional
    """

    type: Optional[StrategyFirstAvailableInformationBindingSchemaType] = Field(
        default=None,
        description="Discriminator that selects which fields apply to this definition.",
    )
    sources: List[StrategyFirstAvailableInformationBindingSchemaSourcesItem] = Field(
        description="Value sources evaluated in the order declared by the configuration."
    )
    default: Optional[StrategyLiteralActionValueSourceSchema] = Field(
        default=None,
        description="Value used when the caller or configured user leaves this field unset.",
    )
