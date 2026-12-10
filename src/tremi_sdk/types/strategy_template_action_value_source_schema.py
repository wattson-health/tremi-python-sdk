from __future__ import annotations
import typing
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from .utils.base_model import BaseModel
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
from .strategy_first_available_information_binding_schema import (
    StrategyFirstAvailableInformationBindingSchema,
)

StrategyTemplateActionValueSourceSchemaType = typing.Union[
    typing.Literal["template"], typing.Any
]


# fernMode variant type for a shared-component member of StrategyTemplateActionValueSourceSchemaBindingsValue
class StrategyTemplateActionValueSourceSchemaBindingsValue_RunInput(
    StrategyRunInputActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyTemplateActionValueSourceSchemaBindingsValue
class StrategyTemplateActionValueSourceSchemaBindingsValue_WorkflowDetailUrl(
    StrategyWorkflowDetailUrlActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyTemplateActionValueSourceSchemaBindingsValue
class StrategyTemplateActionValueSourceSchemaBindingsValue_WorkflowContext(
    StrategyWorkflowContextValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyTemplateActionValueSourceSchemaBindingsValue
class StrategyTemplateActionValueSourceSchemaBindingsValue_AnalysisParameter(
    StrategyAnalysisParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyTemplateActionValueSourceSchemaBindingsValue
class StrategyTemplateActionValueSourceSchemaBindingsValue_MergedAnalysisParameter(
    StrategyMergedAnalysisParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyTemplateActionValueSourceSchemaBindingsValue
class StrategyTemplateActionValueSourceSchemaBindingsValue_ComputedParameter(
    StrategyComputedParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyTemplateActionValueSourceSchemaBindingsValue
class StrategyTemplateActionValueSourceSchemaBindingsValue_ActionResult(
    StrategyActionResultValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyTemplateActionValueSourceSchemaBindingsValue
class StrategyTemplateActionValueSourceSchemaBindingsValue_FirstAvailable(
    StrategyFirstAvailableInformationBindingSchema
):
    pass


# Union type for StrategyTemplateActionValueSourceSchemaBindingsValue
# Pydantic will attempt to validate against each type in order
StrategyTemplateActionValueSourceSchemaBindingsValue = Union[
    StrategyRunInputActionValueSourceSchema,
    StrategyWorkflowDetailUrlActionValueSourceSchema,
    StrategyWorkflowContextValueSourceSchema,
    StrategyAnalysisParameterActionValueSourceSchema,
    StrategyMergedAnalysisParameterActionValueSourceSchema,
    StrategyComputedParameterActionValueSourceSchema,
    StrategyActionResultValueSourceSchema,
    StrategyFirstAvailableInformationBindingSchema,
]
# TypeAdapter for runtime validation of StrategyTemplateActionValueSourceSchemaBindingsValue
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

StrategyTemplateActionValueSourceSchemaBindingsValue_adapter = TypeAdapter(
    StrategyTemplateActionValueSourceSchemaBindingsValue
)


class StrategyTemplateActionValueSourceSchema(BaseModel):
    """Interpolate prose with workflow inputs and explicitly selected information. Fields: template: Text containing ``{{input_key}}`` or ``{{information.alias}}``. bindings: Field-local aliases for typed workflow information. Binding values are resolved once, so their content never becomes another template.

    :param type: Discriminator that selects which fields apply to this definition., defaults to None
    :type type: StrategyTemplateActionValueSourceSchemaType, optional
    :param template: Text or JSON template expanded using the configured value bindings.
    :type template: str
    :param bindings: Field-local aliases for typed workflow information. Binding values are resolved once, so their content never becomes another template., defaults to None
    :type bindings: Dict[str, StrategyTemplateActionValueSourceSchemaBindingsValue], optional
    """

    type: Optional[StrategyTemplateActionValueSourceSchemaType] = Field(
        default=None,
        description="Discriminator that selects which fields apply to this definition.",
    )
    template: str = Field(
        description="Text or JSON template expanded using the configured value bindings."
    )
    bindings: Optional[
        Dict[str, StrategyTemplateActionValueSourceSchemaBindingsValue]
    ] = Field(
        default=None,
        description="Field-local aliases for typed workflow information. Binding values are resolved once, so their content never becomes another template.",
    )
