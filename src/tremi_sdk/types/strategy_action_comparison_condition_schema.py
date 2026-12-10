from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .strategy_action_comparison_condition_schema_operator_enum import (
    StrategyActionComparisonConditionSchemaOperatorEnum,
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


# fernMode variant type for a shared-component member of StrategyActionComparisonConditionSchemaSource
class StrategyActionComparisonConditionSchemaSource_Information(
    StrategyInformationActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyActionComparisonConditionSchemaSource
class StrategyActionComparisonConditionSchemaSource_RunInput(
    StrategyRunInputActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyActionComparisonConditionSchemaSource
class StrategyActionComparisonConditionSchemaSource_WorkflowDetailUrl(
    StrategyWorkflowDetailUrlActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyActionComparisonConditionSchemaSource
class StrategyActionComparisonConditionSchemaSource_WorkflowContext(
    StrategyWorkflowContextValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyActionComparisonConditionSchemaSource
class StrategyActionComparisonConditionSchemaSource_Literal(
    StrategyLiteralActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyActionComparisonConditionSchemaSource
class StrategyActionComparisonConditionSchemaSource_Template(
    StrategyTemplateActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyActionComparisonConditionSchemaSource
class StrategyActionComparisonConditionSchemaSource_JsonTemplate(
    StrategyJsonTemplateActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyActionComparisonConditionSchemaSource
class StrategyActionComparisonConditionSchemaSource_AnalysisParameter(
    StrategyAnalysisParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyActionComparisonConditionSchemaSource
class StrategyActionComparisonConditionSchemaSource_MergedAnalysisParameter(
    StrategyMergedAnalysisParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyActionComparisonConditionSchemaSource
class StrategyActionComparisonConditionSchemaSource_ComputedParameter(
    StrategyComputedParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyActionComparisonConditionSchemaSource
class StrategyActionComparisonConditionSchemaSource_ActionResult(
    StrategyActionResultValueSourceSchema
):
    pass


# Union type for StrategyActionComparisonConditionSchemaSource
# Pydantic will attempt to validate against each type in order
StrategyActionComparisonConditionSchemaSource = Union[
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
# TypeAdapter for runtime validation of StrategyActionComparisonConditionSchemaSource
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

StrategyActionComparisonConditionSchemaSource_adapter = TypeAdapter(
    StrategyActionComparisonConditionSchemaSource
)


class StrategyActionComparisonConditionSchema(BaseModel):
    """Compare a resolved value with an explicitly supplied JSON value.

    :param source: Where the configured or captured value comes from.
    :type source: StrategyActionComparisonConditionSchemaSource
    :param require_value: Whether the rule requires a populated value before it can match., defaults to None
    :type require_value: bool, optional
    :param operator: operator
    :type operator: StrategyActionComparisonConditionSchemaOperatorEnum
    :param value: value
    :type value: Any
    """

    source: StrategyActionComparisonConditionSchemaSource = Field(
        description="Where the configured or captured value comes from."
    )
    require_value: Optional[bool] = Field(
        default=None,
        description="Whether the rule requires a populated value before it can match.",
    )
    operator: StrategyActionComparisonConditionSchemaOperatorEnum
    value: Any
