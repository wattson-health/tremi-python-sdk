from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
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
from .strategy_run_metadata_source_schema import StrategyRunMetadataSourceSchema


# fernMode variant type for a shared-component member of StrategyRunDisplaySchemaContactNameFallback
class StrategyRunDisplaySchemaContactNameFallback_RunInput(
    StrategyRunInputActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyRunDisplaySchemaContactNameFallback
class StrategyRunDisplaySchemaContactNameFallback_WorkflowDetailUrl(
    StrategyWorkflowDetailUrlActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyRunDisplaySchemaContactNameFallback
class StrategyRunDisplaySchemaContactNameFallback_WorkflowContext(
    StrategyWorkflowContextValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyRunDisplaySchemaContactNameFallback
class StrategyRunDisplaySchemaContactNameFallback_AnalysisParameter(
    StrategyAnalysisParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyRunDisplaySchemaContactNameFallback
class StrategyRunDisplaySchemaContactNameFallback_MergedAnalysisParameter(
    StrategyMergedAnalysisParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyRunDisplaySchemaContactNameFallback
class StrategyRunDisplaySchemaContactNameFallback_ComputedParameter(
    StrategyComputedParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyRunDisplaySchemaContactNameFallback
class StrategyRunDisplaySchemaContactNameFallback_ActionResult(
    StrategyActionResultValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyRunDisplaySchemaContactNameFallback
class StrategyRunDisplaySchemaContactNameFallback_RunMetadata(
    StrategyRunMetadataSourceSchema
):
    pass


# Union type for StrategyRunDisplaySchemaContactNameFallback
# Pydantic will attempt to validate against each type in order
StrategyRunDisplaySchemaContactNameFallback = Union[
    StrategyRunInputActionValueSourceSchema,
    StrategyWorkflowDetailUrlActionValueSourceSchema,
    StrategyWorkflowContextValueSourceSchema,
    StrategyAnalysisParameterActionValueSourceSchema,
    StrategyMergedAnalysisParameterActionValueSourceSchema,
    StrategyComputedParameterActionValueSourceSchema,
    StrategyActionResultValueSourceSchema,
    StrategyRunMetadataSourceSchema,
]
# TypeAdapter for runtime validation of StrategyRunDisplaySchemaContactNameFallback
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

StrategyRunDisplaySchemaContactNameFallback_adapter = TypeAdapter(
    StrategyRunDisplaySchemaContactNameFallback
)


# fernMode variant type for a shared-component member of StrategyRunDisplaySchemaBadgesItem
class StrategyRunDisplaySchemaBadgesItem_RunInput(
    StrategyRunInputActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyRunDisplaySchemaBadgesItem
class StrategyRunDisplaySchemaBadgesItem_WorkflowDetailUrl(
    StrategyWorkflowDetailUrlActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyRunDisplaySchemaBadgesItem
class StrategyRunDisplaySchemaBadgesItem_WorkflowContext(
    StrategyWorkflowContextValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyRunDisplaySchemaBadgesItem
class StrategyRunDisplaySchemaBadgesItem_AnalysisParameter(
    StrategyAnalysisParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyRunDisplaySchemaBadgesItem
class StrategyRunDisplaySchemaBadgesItem_MergedAnalysisParameter(
    StrategyMergedAnalysisParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyRunDisplaySchemaBadgesItem
class StrategyRunDisplaySchemaBadgesItem_ComputedParameter(
    StrategyComputedParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyRunDisplaySchemaBadgesItem
class StrategyRunDisplaySchemaBadgesItem_ActionResult(
    StrategyActionResultValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyRunDisplaySchemaBadgesItem
class StrategyRunDisplaySchemaBadgesItem_RunMetadata(StrategyRunMetadataSourceSchema):
    pass


# Union type for StrategyRunDisplaySchemaBadgesItem
# Pydantic will attempt to validate against each type in order
StrategyRunDisplaySchemaBadgesItem = Union[
    StrategyRunInputActionValueSourceSchema,
    StrategyWorkflowDetailUrlActionValueSourceSchema,
    StrategyWorkflowContextValueSourceSchema,
    StrategyAnalysisParameterActionValueSourceSchema,
    StrategyMergedAnalysisParameterActionValueSourceSchema,
    StrategyComputedParameterActionValueSourceSchema,
    StrategyActionResultValueSourceSchema,
    StrategyRunMetadataSourceSchema,
]
# TypeAdapter for runtime validation of StrategyRunDisplaySchemaBadgesItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

StrategyRunDisplaySchemaBadgesItem_adapter = TypeAdapter(
    StrategyRunDisplaySchemaBadgesItem
)


class StrategyRunDisplaySchema(BaseModel):
    """Frozen field choices used only for human-readable run presentation. Fields: contact_name_fallback: Optional scalar source used when no saved name exists. badges: Ordered unique source references; absent values do not occupy space.

    :param contact_name_fallback: Field used as the displayed name when the contact has no saved name. Use run_metadata to read an exact key from that run. If the field has no usable value, the run shows its phone number or email when available., defaults to None
    :type contact_name_fallback: StrategyRunDisplaySchemaContactNameFallback, optional
    :param badges: Ordered field references for automation badges. A run_metadata source displays a string from the run's own metadata. Missing, blank and non-string values are omitted., defaults to None
    :type badges: List[StrategyRunDisplaySchemaBadgesItem], optional
    """

    contact_name_fallback: Optional[StrategyRunDisplaySchemaContactNameFallback] = (
        Field(
            default=None,
            description="Field used as the displayed name when the contact has no saved name. Use run_metadata to read an exact key from that run. If the field has no usable value, the run shows its phone number or email when available.",
        )
    )
    badges: Optional[List[StrategyRunDisplaySchemaBadgesItem]] = Field(
        default=None,
        description="Ordered field references for automation badges. A run_metadata source displays a string from the run's own metadata. Missing, blank and non-string values are omitted.",
    )
