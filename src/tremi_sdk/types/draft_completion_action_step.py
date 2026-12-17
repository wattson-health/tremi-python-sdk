from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from .utils.base_model import BaseModel
from .type3f9enum import Type3f9Enum
from .draft_http_options import DraftHttpOptions
from .strategy_action_follow_up_schema import StrategyActionFollowUpSchema
from .strategy_action_delay_schema import StrategyActionDelaySchema
from .strategy_action_retry_policy_schema import StrategyActionRetryPolicySchema
from .draft_resource_reference import DraftResourceReference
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
from .strategy_list_action_value_source_schema import (
    StrategyListActionValueSourceSchema,
)
from .strategy_first_available_information_binding_schema import (
    StrategyFirstAvailableInformationBindingSchema,
)
from .strategy_action_truth_condition_schema import StrategyActionTruthConditionSchema
from .strategy_action_comparison_condition_schema import (
    StrategyActionComparisonConditionSchema,
)

# Union type for DraftCompletionActionStepActionId
# Pydantic will attempt to validate against each type in order
DraftCompletionActionStepActionId = Union[str, DraftResourceReference]
# TypeAdapter for runtime validation of DraftCompletionActionStepActionId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftCompletionActionStepActionId_adapter = TypeAdapter(
    DraftCompletionActionStepActionId
)


# Union type for DraftCompletionActionStepSenderId
# Pydantic will attempt to validate against each type in order
DraftCompletionActionStepSenderId = Union[str, DraftResourceReference]
# TypeAdapter for runtime validation of DraftCompletionActionStepSenderId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftCompletionActionStepSenderId_adapter = TypeAdapter(
    DraftCompletionActionStepSenderId
)


# Union type for DraftCompletionActionStepTargetStrategyId
# Pydantic will attempt to validate against each type in order
DraftCompletionActionStepTargetStrategyId = Union[str, DraftResourceReference]
# TypeAdapter for runtime validation of DraftCompletionActionStepTargetStrategyId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftCompletionActionStepTargetStrategyId_adapter = TypeAdapter(
    DraftCompletionActionStepTargetStrategyId
)


# fernMode variant type for a shared-component member of DraftCompletionActionStepInputMappingValue
class DraftCompletionActionStepInputMappingValue_Information(
    StrategyInformationActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of DraftCompletionActionStepInputMappingValue
class DraftCompletionActionStepInputMappingValue_RunInput(
    StrategyRunInputActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of DraftCompletionActionStepInputMappingValue
class DraftCompletionActionStepInputMappingValue_WorkflowDetailUrl(
    StrategyWorkflowDetailUrlActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of DraftCompletionActionStepInputMappingValue
class DraftCompletionActionStepInputMappingValue_WorkflowContext(
    StrategyWorkflowContextValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of DraftCompletionActionStepInputMappingValue
class DraftCompletionActionStepInputMappingValue_Literal(
    StrategyLiteralActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of DraftCompletionActionStepInputMappingValue
class DraftCompletionActionStepInputMappingValue_Template(
    StrategyTemplateActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of DraftCompletionActionStepInputMappingValue
class DraftCompletionActionStepInputMappingValue_JsonTemplate(
    StrategyJsonTemplateActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of DraftCompletionActionStepInputMappingValue
class DraftCompletionActionStepInputMappingValue_AnalysisParameter(
    StrategyAnalysisParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of DraftCompletionActionStepInputMappingValue
class DraftCompletionActionStepInputMappingValue_MergedAnalysisParameter(
    StrategyMergedAnalysisParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of DraftCompletionActionStepInputMappingValue
class DraftCompletionActionStepInputMappingValue_ComputedParameter(
    StrategyComputedParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of DraftCompletionActionStepInputMappingValue
class DraftCompletionActionStepInputMappingValue_ActionResult(
    StrategyActionResultValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of DraftCompletionActionStepInputMappingValue
class DraftCompletionActionStepInputMappingValue_FirstAvailable(
    StrategyFirstAvailableActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of DraftCompletionActionStepInputMappingValue
class DraftCompletionActionStepInputMappingValue_List(
    StrategyListActionValueSourceSchema
):
    pass


# Union type for DraftCompletionActionStepInputMappingValue
# Pydantic will attempt to validate against each type in order
DraftCompletionActionStepInputMappingValue = Union[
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
    StrategyListActionValueSourceSchema,
]
# TypeAdapter for runtime validation of DraftCompletionActionStepInputMappingValue
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftCompletionActionStepInputMappingValue_adapter = TypeAdapter(
    DraftCompletionActionStepInputMappingValue
)


# fernMode variant type for a shared-component member of DraftCompletionActionStepBindingsValue
class DraftCompletionActionStepBindingsValue_RunInput(
    StrategyRunInputActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of DraftCompletionActionStepBindingsValue
class DraftCompletionActionStepBindingsValue_WorkflowDetailUrl(
    StrategyWorkflowDetailUrlActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of DraftCompletionActionStepBindingsValue
class DraftCompletionActionStepBindingsValue_WorkflowContext(
    StrategyWorkflowContextValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of DraftCompletionActionStepBindingsValue
class DraftCompletionActionStepBindingsValue_AnalysisParameter(
    StrategyAnalysisParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of DraftCompletionActionStepBindingsValue
class DraftCompletionActionStepBindingsValue_MergedAnalysisParameter(
    StrategyMergedAnalysisParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of DraftCompletionActionStepBindingsValue
class DraftCompletionActionStepBindingsValue_ComputedParameter(
    StrategyComputedParameterActionValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of DraftCompletionActionStepBindingsValue
class DraftCompletionActionStepBindingsValue_ActionResult(
    StrategyActionResultValueSourceSchema
):
    pass


# fernMode variant type for a shared-component member of DraftCompletionActionStepBindingsValue
class DraftCompletionActionStepBindingsValue_FirstAvailable(
    StrategyFirstAvailableInformationBindingSchema
):
    pass


# Union type for DraftCompletionActionStepBindingsValue
# Pydantic will attempt to validate against each type in order
DraftCompletionActionStepBindingsValue = Union[
    StrategyRunInputActionValueSourceSchema,
    StrategyWorkflowDetailUrlActionValueSourceSchema,
    StrategyWorkflowContextValueSourceSchema,
    StrategyAnalysisParameterActionValueSourceSchema,
    StrategyMergedAnalysisParameterActionValueSourceSchema,
    StrategyComputedParameterActionValueSourceSchema,
    StrategyActionResultValueSourceSchema,
    StrategyFirstAvailableInformationBindingSchema,
]
# TypeAdapter for runtime validation of DraftCompletionActionStepBindingsValue
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftCompletionActionStepBindingsValue_adapter = TypeAdapter(
    DraftCompletionActionStepBindingsValue
)


# fernMode variant type for a shared-component member of DraftCompletionActionStepRunWhen
class DraftCompletionActionStepRunWhen_IsTruthy(StrategyActionTruthConditionSchema):
    pass


# fernMode variant type for a shared-component member of DraftCompletionActionStepRunWhen
class DraftCompletionActionStepRunWhen_NotEquals(
    StrategyActionComparisonConditionSchema
):
    pass


# Union type for DraftCompletionActionStepRunWhen
# Pydantic will attempt to validate against each type in order
DraftCompletionActionStepRunWhen = Union[
    StrategyActionTruthConditionSchema, StrategyActionComparisonConditionSchema
]
# TypeAdapter for runtime validation of DraftCompletionActionStepRunWhen
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftCompletionActionStepRunWhen_adapter = TypeAdapter(DraftCompletionActionStepRunWhen)


class DraftCompletionActionStep(BaseModel):
    """Retain stable action step keys and inherited backward-reference checks.

    :param type: type, defaults to None
    :type type: Type3f9Enum, optional
    :param http_request: Connection and request settings for an HTTP action., defaults to None
    :type http_request: DraftHttpOptions, optional
    :param action_id: UUID of the saved configured capability to use. Required when type is capability., defaults to None
    :type action_id: DraftCompletionActionStepActionId, optional
    :param sender_id: Identifier of the authorized sender used for the selected channel., defaults to None
    :type sender_id: DraftCompletionActionStepSenderId, optional
    :param target_strategy_id: Target automation UUID for a run_workflow action. You can save a draft target, but it must be enabled when the action runs. Map destination names to its published input contract., defaults to None
    :type target_strategy_id: DraftCompletionActionStepTargetStrategyId, optional
    :param input_mapping: Map from automation inputs to the values read from the source event or run., defaults to None
    :type input_mapping: Dict[str, DraftCompletionActionStepInputMappingValue], optional
    :param bindings: Action-scoped, nonrecursive aliases. Empty registries retain legacy field-local binding scope. A nonempty registry cannot be mixed with it., defaults to None
    :type bindings: Dict[str, DraftCompletionActionStepBindingsValue], optional
    :param continue_on_error: Whether to continue with later configured work when this action fails., defaults to None
    :type continue_on_error: bool, optional
    :param run_on_workflow_failure: Whether the action is eligible when the workflow is unsuccessful., defaults to None
    :type run_on_workflow_failure: bool, optional
    :param run_only_on_workflow_failure: Whether the action runs exclusively after an unsuccessful workflow., defaults to None
    :type run_only_on_workflow_failure: bool, optional
    :param run_when: Optional value condition evaluated for this action, such as a consent input. The action must also satisfy outcome, approval and prior-action checks., defaults to None
    :type run_when: DraftCompletionActionStepRunWhen, optional
    :param follow_up: Instructions for starting a follow-up run or continuing work after this action., defaults to None
    :type follow_up: StrategyActionFollowUpSchema, optional
    :param delay_before_action: Time to wait before the action first becomes eligible to run., defaults to None
    :type delay_before_action: StrategyActionDelaySchema, optional
    :param retry_policy: Configure bounded exponential retries for a completion action. Fields: max_attempts: Total action attempts, including the initial attempt. initial_delay_minutes: Delay before the first retry. backoff_multiplier: Multiplier applied after each failed attempt. max_delay_minutes: Upper bound for an individual retry delay., defaults to None
    :type retry_policy: StrategyActionRetryPolicySchema, optional
    :param key: Stable machine-readable key referenced by related configuration or lookups.
    :type key: str
    """

    type: Optional[Type3f9Enum] = Field(default=None)
    http_request: Optional[DraftHttpOptions] = Field(
        default=None, description="Connection and request settings for an HTTP action."
    )
    action_id: Optional[DraftCompletionActionStepActionId] = Field(
        default=None,
        description="UUID of the saved configured capability to use. Required when type is capability.",
    )
    sender_id: Optional[DraftCompletionActionStepSenderId] = Field(
        default=None,
        description="Identifier of the authorized sender used for the selected channel.",
    )
    target_strategy_id: Optional[DraftCompletionActionStepTargetStrategyId] = Field(
        default=None,
        description="Target automation UUID for a run_workflow action. You can save a draft target, but it must be enabled when the action runs. Map destination names to its published input contract.",
    )
    input_mapping: Optional[Dict[str, DraftCompletionActionStepInputMappingValue]] = (
        Field(
            default=None,
            description="Map from automation inputs to the values read from the source event or run.",
        )
    )
    bindings: Optional[Dict[str, DraftCompletionActionStepBindingsValue]] = Field(
        default=None,
        description="Action-scoped, nonrecursive aliases. Empty registries retain legacy field-local binding scope. A nonempty registry cannot be mixed with it.",
    )
    continue_on_error: Optional[bool] = Field(
        default=None,
        description="Whether to continue with later configured work when this action fails.",
    )
    run_on_workflow_failure: Optional[bool] = Field(
        default=None,
        description="Whether the action is eligible when the workflow is unsuccessful.",
    )
    run_only_on_workflow_failure: Optional[bool] = Field(
        default=None,
        description="Whether the action runs exclusively after an unsuccessful workflow.",
    )
    run_when: Optional[DraftCompletionActionStepRunWhen] = Field(
        default=None,
        description="Optional value condition evaluated for this action, such as a consent input. The action must also satisfy outcome, approval and prior-action checks.",
    )
    follow_up: Optional[StrategyActionFollowUpSchema] = Field(
        default=None,
        description="Instructions for starting a follow-up run or continuing work after this action.",
    )
    delay_before_action: Optional[StrategyActionDelaySchema] = Field(
        default=None,
        description="Time to wait before the action first becomes eligible to run.",
    )
    retry_policy: Optional[StrategyActionRetryPolicySchema] = Field(
        default=None,
        description="Configure bounded exponential retries for a completion action. Fields: max_attempts: Total action attempts, including the initial attempt. initial_delay_minutes: Delay before the first retry. backoff_multiplier: Multiplier applied after each failed attempt. max_delay_minutes: Upper bound for an individual retry delay.",
    )
    key: str = Field(
        description="Stable machine-readable key referenced by related configuration or lookups."
    )
