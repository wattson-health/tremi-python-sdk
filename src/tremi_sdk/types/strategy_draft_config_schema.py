from __future__ import annotations
from enum import Enum
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .strategy_run_display_schema import StrategyRunDisplaySchema
from .computed_parameter_definition import ComputedParameterDefinition
from .strategy_scheduling_schema import StrategySchedulingSchema
from .strategy_input_schema import StrategyInputSchema
from .draft_inbound_entry import DraftInboundEntry
from .strategy_analysis_field_settings_schema import StrategyAnalysisFieldSettingsSchema
from .strategy_managed_agent_overrides_schema import StrategyManagedAgentOverridesSchema
from .draft_pursuit import DraftPursuit
from .strategy_cancellation_schema import StrategyCancellationSchema
from .draft_completion import DraftCompletion
from .draft_completion_action import DraftCompletionAction
from .draft_completion_action_step import DraftCompletionActionStep
from .strategy_manual_trigger_schema import StrategyManualTriggerSchema
from .draft_external_event_trigger import DraftExternalEventTrigger
from .strategy_prompt_objective_schema import StrategyPromptObjectiveSchema
from .draft_retell_objective import DraftRetellObjective
from .strategy_number_agent_objective_schema import StrategyNumberAgentObjectiveSchema
from .draft_per_channel_objective import DraftPerChannelObjective


class StrategyDraftConfigSchemaSchemaVersion(int, Enum):
    """An enumeration representing different categories.

    :cvar _1: 1
    :vartype _1: int
    """

    _1 = 1

    @staticmethod
    def list():
        """Lists all enum values.

        :return: A list of all enum values.
        :rtype: list
        """
        return list(
            map(
                lambda x: x.value,
                StrategyDraftConfigSchemaSchemaVersion._member_map_.values(),
            )
        )


# fernMode variant type for a shared-component member of StrategyDraftConfigSchemaTrigger
class StrategyDraftConfigSchemaTrigger_Manual(StrategyManualTriggerSchema):
    pass


# fernMode variant type for a shared-component member of StrategyDraftConfigSchemaTrigger
class StrategyDraftConfigSchemaTrigger_ExternalEvent(DraftExternalEventTrigger):
    pass


# Union type for StrategyDraftConfigSchemaTrigger
# Pydantic will attempt to validate against each type in order
StrategyDraftConfigSchemaTrigger = Union[
    StrategyManualTriggerSchema, DraftExternalEventTrigger
]
# TypeAdapter for runtime validation of StrategyDraftConfigSchemaTrigger
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

StrategyDraftConfigSchemaTrigger_adapter = TypeAdapter(StrategyDraftConfigSchemaTrigger)


# fernMode variant type for a shared-component member of StrategyDraftConfigSchemaObjective
class StrategyDraftConfigSchemaObjective_Prompt(StrategyPromptObjectiveSchema):
    pass


# fernMode variant type for a shared-component member of StrategyDraftConfigSchemaObjective
class StrategyDraftConfigSchemaObjective_RetellAgent(DraftRetellObjective):
    pass


# fernMode variant type for a shared-component member of StrategyDraftConfigSchemaObjective
class StrategyDraftConfigSchemaObjective_NumberAgent(
    StrategyNumberAgentObjectiveSchema
):
    pass


# fernMode variant type for a shared-component member of StrategyDraftConfigSchemaObjective
class StrategyDraftConfigSchemaObjective_PerChannel(DraftPerChannelObjective):
    pass


# Union type for StrategyDraftConfigSchemaObjective
# Pydantic will attempt to validate against each type in order
StrategyDraftConfigSchemaObjective = Union[
    StrategyPromptObjectiveSchema,
    DraftRetellObjective,
    StrategyNumberAgentObjectiveSchema,
    DraftPerChannelObjective,
]
# TypeAdapter for runtime validation of StrategyDraftConfigSchemaObjective
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

StrategyDraftConfigSchemaObjective_adapter = TypeAdapter(
    StrategyDraftConfigSchemaObjective
)


class StrategyDraftConfigSchema(BaseModel):
    """A complete authoring definition with explicit pending resource references.

    :param run_display: Field mappings used to display labels and summary values for run history., defaults to None
    :type run_display: StrategyRunDisplaySchema, optional
    :param schema_version: Version of the automation configuration schema used by this document., defaults to None
    :type schema_version: StrategyDraftConfigSchemaSchemaVersion, optional
    :param auto_acknowledge: Whether to release eligible follow-up actions automatically after analysis finishes., defaults to None
    :type auto_acknowledge: bool, optional
    :param merge_preserve_nonempty: Whether merging keeps an earlier nonempty value when a later observation is empty., defaults to None
    :type merge_preserve_nonempty: bool, optional
    :param computed_parameters: Named calculations built from run inputs, event data, or captured analysis., defaults to None
    :type computed_parameters: List[ComputedParameterDefinition], optional
    :param max_workflow_depth: Maximum number of linked workflow levels allowed by this automation., defaults to None
    :type max_workflow_depth: int, optional
    :param scheduling: Select an optional datetime input and the first-outreach hours policy. The override bypasses business and contact hours for the first scheduled outreach only. Subsequent steps always use the normal cadence and hours. Fields: scheduled_at_input: Declared datetime input whose normalized value supplies the first-outreach target. None leaves scheduling to the direct request. override_business_hours: Honor the requested first time even outside both business and contact hours; defaults to respecting those restrictions., defaults to None
    :type scheduling: StrategySchedulingSchema, optional
    :param inputs: Ordered input definitions that specify what callers can supply to the automation.
    :type inputs: List[StrategyInputSchema]
    :param trigger: Rule defining how an event can start the automation.
    :type trigger: StrategyDraftConfigSchemaTrigger
    :param inbound_entries: Automation entry rules for incoming calls or messages., defaults to None
    :type inbound_entries: List[DraftInboundEntry], optional
    :param objective: Instructions or selected agent that define what outreach is meant to accomplish., defaults to None
    :type objective: StrategyDraftConfigSchemaObjective, optional
    :param analysis_field_settings: Channel-scoped labels survive agent changes and are frozen with each run., defaults to None
    :type analysis_field_settings: StrategyAnalysisFieldSettingsSchema, optional
    :param managed_agent_overrides: Independent managed routing for Calls and Chats, including shared prompts., defaults to None
    :type managed_agent_overrides: StrategyManagedAgentOverridesSchema, optional
    :param pursuit: Preserve the full cadence and pending stop events during authoring.
    :type pursuit: DraftPursuit
    :param cancellation: Opt-in alternatives for stopping the entire workflow, including its actions., defaults to None
    :type cancellation: StrategyCancellationSchema, optional
    :param completion: Preserve completion conditions and their existing timeout rules.
    :type completion: DraftCompletion
    :param completion_action: Follow-up action that runs for the matching automation outcome., defaults to None
    :type completion_action: DraftCompletionAction, optional
    :param completion_actions: Ordered follow-up actions that can run when the automation reaches a final outcome., defaults to None
    :type completion_actions: List[DraftCompletionActionStep], optional
    """

    run_display: Optional[StrategyRunDisplaySchema] = Field(
        default=None,
        description="Field mappings used to display labels and summary values for run history.",
    )
    schema_version: Optional[StrategyDraftConfigSchemaSchemaVersion] = Field(
        default=None,
        description="Version of the automation configuration schema used by this document.",
    )
    auto_acknowledge: Optional[bool] = Field(
        default=None,
        description="Whether to release eligible follow-up actions automatically after analysis finishes.",
    )
    merge_preserve_nonempty: Optional[bool] = Field(
        default=None,
        description="Whether merging keeps an earlier nonempty value when a later observation is empty.",
    )
    computed_parameters: Optional[List[ComputedParameterDefinition]] = Field(
        default=None,
        description="Named calculations built from run inputs, event data, or captured analysis.",
    )
    max_workflow_depth: Optional[int] = Field(
        default=None,
        description="Maximum number of linked workflow levels allowed by this automation.",
    )
    scheduling: Optional[StrategySchedulingSchema] = Field(
        default=None,
        description="Select an optional datetime input and the first-outreach hours policy. The override bypasses business and contact hours for the first scheduled outreach only. Subsequent steps always use the normal cadence and hours. Fields: scheduled_at_input: Declared datetime input whose normalized value supplies the first-outreach target. None leaves scheduling to the direct request. override_business_hours: Honor the requested first time even outside both business and contact hours; defaults to respecting those restrictions.",
    )
    inputs: List[StrategyInputSchema] = Field(
        description="Ordered input definitions that specify what callers can supply to the automation."
    )
    trigger: StrategyDraftConfigSchemaTrigger = Field(
        description="Rule defining how an event can start the automation."
    )
    inbound_entries: Optional[List[DraftInboundEntry]] = Field(
        default=None,
        description="Automation entry rules for incoming calls or messages.",
    )
    objective: Optional[StrategyDraftConfigSchemaObjective] = Field(
        default=None,
        description="Instructions or selected agent that define what outreach is meant to accomplish.",
    )
    analysis_field_settings: Optional[StrategyAnalysisFieldSettingsSchema] = Field(
        default=None,
        description="Channel-scoped labels survive agent changes and are frozen with each run.",
    )
    managed_agent_overrides: Optional[StrategyManagedAgentOverridesSchema] = Field(
        default=None,
        description="Independent managed routing for Calls and Chats, including shared prompts.",
    )
    pursuit: DraftPursuit = Field(
        description="Preserve the full cadence and pending stop events during authoring."
    )
    cancellation: Optional[StrategyCancellationSchema] = Field(
        default=None,
        description="Opt-in alternatives for stopping the entire workflow, including its actions.",
    )
    completion: DraftCompletion = Field(
        description="Preserve completion conditions and their existing timeout rules."
    )
    completion_action: Optional[DraftCompletionAction] = Field(
        default=None,
        description="Follow-up action that runs for the matching automation outcome.",
    )
    completion_actions: Optional[List[DraftCompletionActionStep]] = Field(
        default=None,
        description="Ordered follow-up actions that can run when the automation reaches a final outcome.",
    )
