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

StrategyFirstAvailableActionValueSourceSchemaType = typing.Union[
    typing.Literal["first_available"], typing.Any
]


# fernMode variant type for a shared-component member of StrategyFirstAvailableActionValueSourceSchemaSourcesItem
class StrategyFirstAvailableActionValueSourceSchemaSourcesItem_Information(
    StrategyInformationActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyFirstAvailableActionValueSourceSchemaSourcesItem
class StrategyFirstAvailableActionValueSourceSchemaSourcesItem_RunInput(
    StrategyRunInputActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyFirstAvailableActionValueSourceSchemaSourcesItem
class StrategyFirstAvailableActionValueSourceSchemaSourcesItem_WorkflowDetailUrl(
    StrategyWorkflowDetailUrlActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyFirstAvailableActionValueSourceSchemaSourcesItem
class StrategyFirstAvailableActionValueSourceSchemaSourcesItem_WorkflowContext(
    StrategyWorkflowContextValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyFirstAvailableActionValueSourceSchemaSourcesItem
class StrategyFirstAvailableActionValueSourceSchemaSourcesItem_Literal(
    StrategyLiteralActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyFirstAvailableActionValueSourceSchemaSourcesItem
class StrategyFirstAvailableActionValueSourceSchemaSourcesItem_Template(
    StrategyTemplateActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyFirstAvailableActionValueSourceSchemaSourcesItem
class StrategyFirstAvailableActionValueSourceSchemaSourcesItem_JsonTemplate(
    StrategyJsonTemplateActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyFirstAvailableActionValueSourceSchemaSourcesItem
class StrategyFirstAvailableActionValueSourceSchemaSourcesItem_AnalysisParameter(
    StrategyAnalysisParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyFirstAvailableActionValueSourceSchemaSourcesItem
class StrategyFirstAvailableActionValueSourceSchemaSourcesItem_MergedAnalysisParameter(
    StrategyMergedAnalysisParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyFirstAvailableActionValueSourceSchemaSourcesItem
class StrategyFirstAvailableActionValueSourceSchemaSourcesItem_ComputedParameter(
    StrategyComputedParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyFirstAvailableActionValueSourceSchemaSourcesItem
class StrategyFirstAvailableActionValueSourceSchemaSourcesItem_ActionResult(
    StrategyActionResultValueSourceSchema
):
    pass


# Union type for StrategyFirstAvailableActionValueSourceSchemaSourcesItem
# Pydantic will attempt to validate against each type in order
StrategyFirstAvailableActionValueSourceSchemaSourcesItem = Union[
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
]
# TypeAdapter for runtime validation of StrategyFirstAvailableActionValueSourceSchemaSourcesItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

StrategyFirstAvailableActionValueSourceSchemaSourcesItem_adapter = TypeAdapter(
    StrategyFirstAvailableActionValueSourceSchemaSourcesItem
)


class StrategyFirstAvailableActionValueSourceSchema(BaseModel):
    """Try ordered action sources before an optional explicit literal default. Sources are ordinary leaves, never list builders or other fallback chains. A null default means no default; a literal object may explicitly supply null.

    :param type: Discriminator that selects which fields apply to this definition., defaults to None
    :type type: StrategyFirstAvailableActionValueSourceSchemaType, optional
    :param sources: Value sources evaluated in the order declared by the configuration.
    :type sources: List[StrategyFirstAvailableActionValueSourceSchemaSourcesItem]
    :param default: Value used when the caller or configured user leaves this field unset., defaults to None
    :type default: StrategyLiteralActionValueSourceSchema, optional
    """

    type: Optional[StrategyFirstAvailableActionValueSourceSchemaType] = Field(
        default=None,
        description="Discriminator that selects which fields apply to this definition.",
    )
    sources: List[StrategyFirstAvailableActionValueSourceSchemaSourcesItem] = Field(
        description="Value sources evaluated in the order declared by the configuration."
    )
    default: Optional[StrategyLiteralActionValueSourceSchema] = Field(
        default=None,
        description="Value used when the caller or configured user leaves this field unset.",
    )
