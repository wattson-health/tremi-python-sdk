"""Lazy model exports.

Names are resolved on first attribute access via PEP 562 ``__getattr__``,
then cached in module globals. Avoids the multi-second eager-import cost
on SDKs with thousands of generated models.
"""

import importlib
import threading
import typing

import pydantic

from .utils import base_model as _base_model

if typing.TYPE_CHECKING:
    from .public_action_execution import PublicActionExecution as PublicActionExecution
    from .actions_rerun_create_request import (
        ActionsRerunCreateRequest as ActionsRerunCreateRequest,
    )
    from .strategy_action_execution_resume_request import (
        StrategyActionExecutionResumeRequest as StrategyActionExecutionResumeRequest,
    )
    from .public_action_skip_context import (
        PublicActionSkipContext as PublicActionSkipContext,
    )
    from .action_skip_request import ActionSkipRequest as ActionSkipRequest
    from .paginated_public_automation_summary_list import (
        PaginatedPublicAutomationSummaryList as PaginatedPublicAutomationSummaryList,
    )
    from .automations_list_request_ordering import (
        AutomationsListRequestOrdering as AutomationsListRequestOrdering,
    )
    from .public_automation_create_request import (
        PublicAutomationCreateRequest as PublicAutomationCreateRequest,
    )
    from .public_automation_summary import (
        PublicAutomationSummary as PublicAutomationSummary,
    )
    from .public_automation_detail import (
        PublicAutomationDetail as PublicAutomationDetail,
    )
    from .patched_public_automation_metadata_request import (
        PatchedPublicAutomationMetadataRequest as PatchedPublicAutomationMetadataRequest,
    )
    from .public_automation_metadata import (
        PublicAutomationMetadata as PublicAutomationMetadata,
    )
    from .strategy_activation_preflight import (
        StrategyActivationPreflight as StrategyActivationPreflight,
    )
    from .public_bulk_run_request import PublicBulkRunRequest as PublicBulkRunRequest
    from .public_bulk_run_result import PublicBulkRunResult as PublicBulkRunResult
    from .public_bulk_run_preview import PublicBulkRunPreview as PublicBulkRunPreview
    from .strategy_configuration_state import (
        StrategyConfigurationState as StrategyConfigurationState,
    )
    from .strategy_configuration_save_request import (
        StrategyConfigurationSaveRequest as StrategyConfigurationSaveRequest,
    )
    from .configuration_draft_token import (
        ConfigurationDraftToken as ConfigurationDraftToken,
    )
    from .configuration_preflight import (
        ConfigurationPreflight as ConfigurationPreflight,
    )
    from .configuration_publication_request import (
        ConfigurationPublicationRequest as ConfigurationPublicationRequest,
    )
    from .strategy_configuration_version import (
        StrategyConfigurationVersion as StrategyConfigurationVersion,
    )
    from .strategy_activation_request import (
        StrategyActivationRequest as StrategyActivationRequest,
    )
    from .patched_run_metadata_patch import (
        PatchedRunMetadataPatch as PatchedRunMetadataPatch,
    )
    from .run_metadata_patch import RunMetadataPatch as RunMetadataPatch
    from .public_automation_run_request import (
        PublicAutomationRunRequest as PublicAutomationRunRequest,
    )
    from .public_automation_run_receipt import (
        PublicAutomationRunReceipt as PublicAutomationRunReceipt,
    )
    from .draft_setup_options import DraftSetupOptions as DraftSetupOptions
    from .public_draft_setup_option import (
        PublicDraftSetupOption as PublicDraftSetupOption,
    )
    from .strategy_validation_request import (
        StrategyValidationRequest as StrategyValidationRequest,
    )
    from .strategy_validation_response import (
        StrategyValidationResponse as StrategyValidationResponse,
    )
    from .strategy_capability_app_list_projection import (
        StrategyCapabilityAppListProjection as StrategyCapabilityAppListProjection,
    )
    from .strategy_capability_list_projection import (
        StrategyCapabilityListProjection as StrategyCapabilityListProjection,
    )
    from .capabilities_components_retrieve_request_kind import (
        CapabilitiesComponentsRetrieveRequestKind as CapabilitiesComponentsRetrieveRequestKind,
    )
    from .strategy_capability_property_list_projection import (
        StrategyCapabilityPropertyListProjection as StrategyCapabilityPropertyListProjection,
    )
    from .strategy_capability_configuration_bundle_projection import (
        StrategyCapabilityConfigurationBundleProjection as StrategyCapabilityConfigurationBundleProjection,
    )
    from .strategy_capability_option_list_projection import (
        StrategyCapabilityOptionListProjection as StrategyCapabilityOptionListProjection,
    )
    from .strategy_capability_provider_list_projection import (
        StrategyCapabilityProviderListProjection as StrategyCapabilityProviderListProjection,
    )
    from .public_communication_record import (
        PublicCommunicationRecord as PublicCommunicationRecord,
    )
    from .paginated_public_configured_capability_list import (
        PaginatedPublicConfiguredCapabilityList as PaginatedPublicConfiguredCapabilityList,
    )
    from .configured_capabilities_list_request_kind import (
        ConfiguredCapabilitiesListRequestKind as ConfiguredCapabilitiesListRequestKind,
    )
    from .configured_capabilities_list_request_ordering import (
        ConfiguredCapabilitiesListRequestOrdering as ConfiguredCapabilitiesListRequestOrdering,
    )
    from .configured_capabilities_list_request_status import (
        ConfiguredCapabilitiesListRequestStatus as ConfiguredCapabilitiesListRequestStatus,
    )
    from .public_configured_capability_request import (
        PublicConfiguredCapabilityRequest as PublicConfiguredCapabilityRequest,
    )
    from .public_configured_capability import (
        PublicConfiguredCapability as PublicConfiguredCapability,
    )
    from .public_configured_capability_detail import (
        PublicConfiguredCapabilityDetail as PublicConfiguredCapabilityDetail,
    )
    from .patched_public_configured_capability_request import (
        PatchedPublicConfiguredCapabilityRequest as PatchedPublicConfiguredCapabilityRequest,
    )
    from .strategy_configured_capability_deploy_request import (
        StrategyConfiguredCapabilityDeployRequest as StrategyConfiguredCapabilityDeployRequest,
    )
    from .paginated_public_connection_list import (
        PaginatedPublicConnectionList as PaginatedPublicConnectionList,
    )
    from .connections_list_request_environment import (
        ConnectionsListRequestEnvironment as ConnectionsListRequestEnvironment,
    )
    from .connections_list_request_ordering import (
        ConnectionsListRequestOrdering as ConnectionsListRequestOrdering,
    )
    from .connections_list_request_provider import (
        ConnectionsListRequestProvider as ConnectionsListRequestProvider,
    )
    from .connections_list_request_status import (
        ConnectionsListRequestStatus as ConnectionsListRequestStatus,
    )
    from .public_connection_create import (
        PublicConnectionCreate as PublicConnectionCreate,
    )
    from .public_connection import PublicConnection as PublicConnection
    from .public_connection_secret import (
        PublicConnectionSecret as PublicConnectionSecret,
    )
    from .public_organization import PublicOrganization as PublicOrganization
    from .public_pipedream_account_sync import (
        PublicPipedreamAccountSync as PublicPipedreamAccountSync,
    )
    from .pipedream_app_catalog import PipedreamAppCatalog as PipedreamAppCatalog
    from .pipedream_connect_session_status import (
        PipedreamConnectSessionStatus as PipedreamConnectSessionStatus,
    )
    from .public_pipedream_connect_token_request import (
        PublicPipedreamConnectTokenRequest as PublicPipedreamConnectTokenRequest,
    )
    from .pipedream_connect_token_result import (
        PipedreamConnectTokenResult as PipedreamConnectTokenResult,
    )
    from .strategy_recipe_list import StrategyRecipeList as StrategyRecipeList
    from .strategy_recipe import StrategyRecipe as StrategyRecipe
    from .strategy_recipe_copy import StrategyRecipeCopy as StrategyRecipeCopy
    from .strategy_recipe_prepare import StrategyRecipePrepare as StrategyRecipePrepare
    from .recipe_prepared import RecipePrepared as RecipePrepared
    from .recipe_slot_options_request import (
        RecipeSlotOptionsRequest as RecipeSlotOptionsRequest,
    )
    from .recipe_slot_option import RecipeSlotOption as RecipeSlotOption
    from .paginated_public_run_group_list import (
        PaginatedPublicRunGroupList as PaginatedPublicRunGroupList,
    )
    from .run_groups_list_request_ordering import (
        RunGroupsListRequestOrdering as RunGroupsListRequestOrdering,
    )
    from .run_groups_list_request_status import (
        RunGroupsListRequestStatus as RunGroupsListRequestStatus,
    )
    from .public_run_group import PublicRunGroup as PublicRunGroup
    from .public_run_group_action import PublicRunGroupAction as PublicRunGroupAction
    from .paginated_public_run_group_row_list import (
        PaginatedPublicRunGroupRowList as PaginatedPublicRunGroupRowList,
    )
    from .paginated_public_automation_run_list import (
        PaginatedPublicAutomationRunList as PaginatedPublicAutomationRunList,
    )
    from .runs_list_request_ordering import (
        RunsListRequestOrdering as RunsListRequestOrdering,
    )
    from .runs_list_request_status import RunsListRequestStatus as RunsListRequestStatus
    from .public_automation_run import PublicAutomationRun as PublicAutomationRun
    from .strategy_run_acknowledge import (
        StrategyRunAcknowledge as StrategyRunAcknowledge,
    )
    from .paginated_public_action_execution_list import (
        PaginatedPublicActionExecutionList as PaginatedPublicActionExecutionList,
    )
    from .strategy_analysis_review import (
        StrategyAnalysisReview as StrategyAnalysisReview,
    )
    from .patched_strategy_analysis_correction import (
        PatchedStrategyAnalysisCorrection as PatchedStrategyAnalysisCorrection,
    )
    from .paginated_public_run_dispatch_list import (
        PaginatedPublicRunDispatchList as PaginatedPublicRunDispatchList,
    )
    from .strategy_run_resume_review import (
        StrategyRunResumeReview as StrategyRunResumeReview,
    )
    from .bad_request_error_body import BadRequestErrorBody as BadRequestErrorBody
    from .forbidden_error_body import ForbiddenErrorBody as ForbiddenErrorBody
    from .service_unavailable_error_body import (
        ServiceUnavailableErrorBody as ServiceUnavailableErrorBody,
    )
    from .public_action_execution_status_enum import (
        PublicActionExecutionStatusEnum as PublicActionExecutionStatusEnum,
    )
    from .public_action_skip_controls import (
        PublicActionSkipControls as PublicActionSkipControls,
    )
    from .action_replacement_field import (
        ActionReplacementField as ActionReplacementField,
    )
    from .value_type_enum import ValueTypeEnum as ValueTypeEnum
    from .status082enum import Status082Enum as Status082Enum
    from .strategy_draft_config_schema import (
        StrategyDraftConfigSchema as StrategyDraftConfigSchema,
        StrategyDraftConfigSchemaSchemaVersion as StrategyDraftConfigSchemaSchemaVersion,
        StrategyDraftConfigSchemaTrigger as StrategyDraftConfigSchemaTrigger,
        StrategyDraftConfigSchemaObjective as StrategyDraftConfigSchemaObjective,
        StrategyDraftConfigSchemaTrigger_Manual as StrategyDraftConfigSchemaTrigger_Manual,
        StrategyDraftConfigSchemaTrigger_ExternalEvent as StrategyDraftConfigSchemaTrigger_ExternalEvent,
        StrategyDraftConfigSchemaObjective_Prompt as StrategyDraftConfigSchemaObjective_Prompt,
        StrategyDraftConfigSchemaObjective_RetellAgent as StrategyDraftConfigSchemaObjective_RetellAgent,
        StrategyDraftConfigSchemaObjective_NumberAgent as StrategyDraftConfigSchemaObjective_NumberAgent,
        StrategyDraftConfigSchemaObjective_PerChannel as StrategyDraftConfigSchemaObjective_PerChannel,
    )
    from .strategy_draft_setup_schema import (
        StrategyDraftSetupSchema as StrategyDraftSetupSchema,
    )
    from .recipe_source import RecipeSource as RecipeSource
    from .strategy_run_display_schema import (
        StrategyRunDisplaySchema as StrategyRunDisplaySchema,
        StrategyRunDisplaySchemaContactNameFallback as StrategyRunDisplaySchemaContactNameFallback,
        StrategyRunDisplaySchemaBadgesItem as StrategyRunDisplaySchemaBadgesItem,
        StrategyRunDisplaySchemaContactNameFallback_RunInput as StrategyRunDisplaySchemaContactNameFallback_RunInput,
        StrategyRunDisplaySchemaContactNameFallback_WorkflowDetailUrl as StrategyRunDisplaySchemaContactNameFallback_WorkflowDetailUrl,
        StrategyRunDisplaySchemaContactNameFallback_WorkflowContext as StrategyRunDisplaySchemaContactNameFallback_WorkflowContext,
        StrategyRunDisplaySchemaContactNameFallback_AnalysisParameter as StrategyRunDisplaySchemaContactNameFallback_AnalysisParameter,
        StrategyRunDisplaySchemaContactNameFallback_MergedAnalysisParameter as StrategyRunDisplaySchemaContactNameFallback_MergedAnalysisParameter,
        StrategyRunDisplaySchemaContactNameFallback_ComputedParameter as StrategyRunDisplaySchemaContactNameFallback_ComputedParameter,
        StrategyRunDisplaySchemaContactNameFallback_ActionResult as StrategyRunDisplaySchemaContactNameFallback_ActionResult,
        StrategyRunDisplaySchemaContactNameFallback_RunMetadata as StrategyRunDisplaySchemaContactNameFallback_RunMetadata,
        StrategyRunDisplaySchemaBadgesItem_RunInput as StrategyRunDisplaySchemaBadgesItem_RunInput,
        StrategyRunDisplaySchemaBadgesItem_WorkflowDetailUrl as StrategyRunDisplaySchemaBadgesItem_WorkflowDetailUrl,
        StrategyRunDisplaySchemaBadgesItem_WorkflowContext as StrategyRunDisplaySchemaBadgesItem_WorkflowContext,
        StrategyRunDisplaySchemaBadgesItem_AnalysisParameter as StrategyRunDisplaySchemaBadgesItem_AnalysisParameter,
        StrategyRunDisplaySchemaBadgesItem_MergedAnalysisParameter as StrategyRunDisplaySchemaBadgesItem_MergedAnalysisParameter,
        StrategyRunDisplaySchemaBadgesItem_ComputedParameter as StrategyRunDisplaySchemaBadgesItem_ComputedParameter,
        StrategyRunDisplaySchemaBadgesItem_ActionResult as StrategyRunDisplaySchemaBadgesItem_ActionResult,
        StrategyRunDisplaySchemaBadgesItem_RunMetadata as StrategyRunDisplaySchemaBadgesItem_RunMetadata,
    )
    from .computed_parameter_definition import (
        ComputedParameterDefinition as ComputedParameterDefinition,
    )
    from .strategy_scheduling_schema import (
        StrategySchedulingSchema as StrategySchedulingSchema,
    )
    from .strategy_input_schema import (
        StrategyInputSchema as StrategyInputSchema,
        StrategyInputSchemaContactField as StrategyInputSchemaContactField,
    )
    from .draft_inbound_entry import (
        DraftInboundEntry as DraftInboundEntry,
        DraftInboundEntryPhoneNumberId as DraftInboundEntryPhoneNumberId,
    )
    from .strategy_analysis_field_settings_schema import (
        StrategyAnalysisFieldSettingsSchema as StrategyAnalysisFieldSettingsSchema,
    )
    from .strategy_managed_agent_overrides_schema import (
        StrategyManagedAgentOverridesSchema as StrategyManagedAgentOverridesSchema,
    )
    from .draft_pursuit import (
        DraftPursuit as DraftPursuit,
        DraftPursuitStepsItem as DraftPursuitStepsItem,
        DraftPursuitStopConditionsItem as DraftPursuitStopConditionsItem,
        DraftPursuitStepsItem_Message as DraftPursuitStepsItem_Message,
        DraftPursuitStepsItem_Email as DraftPursuitStepsItem_Email,
        DraftPursuitStepsItem_Call as DraftPursuitStepsItem_Call,
        DraftPursuitStepsItem_Chat as DraftPursuitStepsItem_Chat,
        DraftPursuitStopConditionsItem_CallAnswered as DraftPursuitStopConditionsItem_CallAnswered,
        DraftPursuitStopConditionsItem_SmsReplyReceived as DraftPursuitStopConditionsItem_SmsReplyReceived,
        DraftPursuitStopConditionsItem_ReachedVoicemail as DraftPursuitStopConditionsItem_ReachedVoicemail,
        DraftPursuitStopConditionsItem_ChatEnded as DraftPursuitStopConditionsItem_ChatEnded,
        DraftPursuitStopConditionsItem_UserResponded as DraftPursuitStopConditionsItem_UserResponded,
        DraftPursuitStopConditionsItem_IncomingChatReceived as DraftPursuitStopConditionsItem_IncomingChatReceived,
        DraftPursuitStopConditionsItem_IncomingCallReceived as DraftPursuitStopConditionsItem_IncomingCallReceived,
        DraftPursuitStopConditionsItem_AnalysisParameter as DraftPursuitStopConditionsItem_AnalysisParameter,
        DraftPursuitStopConditionsItem_ExternalEvent as DraftPursuitStopConditionsItem_ExternalEvent,
    )
    from .strategy_cancellation_schema import (
        StrategyCancellationSchema as StrategyCancellationSchema,
    )
    from .draft_completion import (
        DraftCompletion as DraftCompletion,
        DraftCompletionConditionsItem as DraftCompletionConditionsItem,
        DraftCompletionConditionsItem_CallAnswered as DraftCompletionConditionsItem_CallAnswered,
        DraftCompletionConditionsItem_ReachedVoicemail as DraftCompletionConditionsItem_ReachedVoicemail,
        DraftCompletionConditionsItem_ChatEnded as DraftCompletionConditionsItem_ChatEnded,
        DraftCompletionConditionsItem_UserResponded as DraftCompletionConditionsItem_UserResponded,
        DraftCompletionConditionsItem_AnalysisParameter as DraftCompletionConditionsItem_AnalysisParameter,
        DraftCompletionConditionsItem_ExternalEvent as DraftCompletionConditionsItem_ExternalEvent,
    )
    from .draft_completion_action import (
        DraftCompletionAction as DraftCompletionAction,
        DraftCompletionActionActionId as DraftCompletionActionActionId,
        DraftCompletionActionSenderId as DraftCompletionActionSenderId,
        DraftCompletionActionTargetStrategyId as DraftCompletionActionTargetStrategyId,
        DraftCompletionActionInputMappingValue as DraftCompletionActionInputMappingValue,
        DraftCompletionActionBindingsValue as DraftCompletionActionBindingsValue,
        DraftCompletionActionRunWhen as DraftCompletionActionRunWhen,
        DraftCompletionActionInputMappingValue_Information as DraftCompletionActionInputMappingValue_Information,
        DraftCompletionActionInputMappingValue_RunInput as DraftCompletionActionInputMappingValue_RunInput,
        DraftCompletionActionInputMappingValue_WorkflowDetailUrl as DraftCompletionActionInputMappingValue_WorkflowDetailUrl,
        DraftCompletionActionInputMappingValue_WorkflowContext as DraftCompletionActionInputMappingValue_WorkflowContext,
        DraftCompletionActionInputMappingValue_Literal as DraftCompletionActionInputMappingValue_Literal,
        DraftCompletionActionInputMappingValue_Template as DraftCompletionActionInputMappingValue_Template,
        DraftCompletionActionInputMappingValue_JsonTemplate as DraftCompletionActionInputMappingValue_JsonTemplate,
        DraftCompletionActionInputMappingValue_AnalysisParameter as DraftCompletionActionInputMappingValue_AnalysisParameter,
        DraftCompletionActionInputMappingValue_MergedAnalysisParameter as DraftCompletionActionInputMappingValue_MergedAnalysisParameter,
        DraftCompletionActionInputMappingValue_ComputedParameter as DraftCompletionActionInputMappingValue_ComputedParameter,
        DraftCompletionActionInputMappingValue_ActionResult as DraftCompletionActionInputMappingValue_ActionResult,
        DraftCompletionActionInputMappingValue_FirstAvailable as DraftCompletionActionInputMappingValue_FirstAvailable,
        DraftCompletionActionInputMappingValue_List as DraftCompletionActionInputMappingValue_List,
        DraftCompletionActionBindingsValue_RunInput as DraftCompletionActionBindingsValue_RunInput,
        DraftCompletionActionBindingsValue_WorkflowDetailUrl as DraftCompletionActionBindingsValue_WorkflowDetailUrl,
        DraftCompletionActionBindingsValue_WorkflowContext as DraftCompletionActionBindingsValue_WorkflowContext,
        DraftCompletionActionBindingsValue_AnalysisParameter as DraftCompletionActionBindingsValue_AnalysisParameter,
        DraftCompletionActionBindingsValue_MergedAnalysisParameter as DraftCompletionActionBindingsValue_MergedAnalysisParameter,
        DraftCompletionActionBindingsValue_ComputedParameter as DraftCompletionActionBindingsValue_ComputedParameter,
        DraftCompletionActionBindingsValue_ActionResult as DraftCompletionActionBindingsValue_ActionResult,
        DraftCompletionActionBindingsValue_FirstAvailable as DraftCompletionActionBindingsValue_FirstAvailable,
        DraftCompletionActionRunWhen_IsTruthy as DraftCompletionActionRunWhen_IsTruthy,
        DraftCompletionActionRunWhen_NotEquals as DraftCompletionActionRunWhen_NotEquals,
    )
    from .draft_completion_action_step import (
        DraftCompletionActionStep as DraftCompletionActionStep,
        DraftCompletionActionStepActionId as DraftCompletionActionStepActionId,
        DraftCompletionActionStepSenderId as DraftCompletionActionStepSenderId,
        DraftCompletionActionStepTargetStrategyId as DraftCompletionActionStepTargetStrategyId,
        DraftCompletionActionStepInputMappingValue as DraftCompletionActionStepInputMappingValue,
        DraftCompletionActionStepBindingsValue as DraftCompletionActionStepBindingsValue,
        DraftCompletionActionStepRunWhen as DraftCompletionActionStepRunWhen,
        DraftCompletionActionStepInputMappingValue_Information as DraftCompletionActionStepInputMappingValue_Information,
        DraftCompletionActionStepInputMappingValue_RunInput as DraftCompletionActionStepInputMappingValue_RunInput,
        DraftCompletionActionStepInputMappingValue_WorkflowDetailUrl as DraftCompletionActionStepInputMappingValue_WorkflowDetailUrl,
        DraftCompletionActionStepInputMappingValue_WorkflowContext as DraftCompletionActionStepInputMappingValue_WorkflowContext,
        DraftCompletionActionStepInputMappingValue_Literal as DraftCompletionActionStepInputMappingValue_Literal,
        DraftCompletionActionStepInputMappingValue_Template as DraftCompletionActionStepInputMappingValue_Template,
        DraftCompletionActionStepInputMappingValue_JsonTemplate as DraftCompletionActionStepInputMappingValue_JsonTemplate,
        DraftCompletionActionStepInputMappingValue_AnalysisParameter as DraftCompletionActionStepInputMappingValue_AnalysisParameter,
        DraftCompletionActionStepInputMappingValue_MergedAnalysisParameter as DraftCompletionActionStepInputMappingValue_MergedAnalysisParameter,
        DraftCompletionActionStepInputMappingValue_ComputedParameter as DraftCompletionActionStepInputMappingValue_ComputedParameter,
        DraftCompletionActionStepInputMappingValue_ActionResult as DraftCompletionActionStepInputMappingValue_ActionResult,
        DraftCompletionActionStepInputMappingValue_FirstAvailable as DraftCompletionActionStepInputMappingValue_FirstAvailable,
        DraftCompletionActionStepInputMappingValue_List as DraftCompletionActionStepInputMappingValue_List,
        DraftCompletionActionStepBindingsValue_RunInput as DraftCompletionActionStepBindingsValue_RunInput,
        DraftCompletionActionStepBindingsValue_WorkflowDetailUrl as DraftCompletionActionStepBindingsValue_WorkflowDetailUrl,
        DraftCompletionActionStepBindingsValue_WorkflowContext as DraftCompletionActionStepBindingsValue_WorkflowContext,
        DraftCompletionActionStepBindingsValue_AnalysisParameter as DraftCompletionActionStepBindingsValue_AnalysisParameter,
        DraftCompletionActionStepBindingsValue_MergedAnalysisParameter as DraftCompletionActionStepBindingsValue_MergedAnalysisParameter,
        DraftCompletionActionStepBindingsValue_ComputedParameter as DraftCompletionActionStepBindingsValue_ComputedParameter,
        DraftCompletionActionStepBindingsValue_ActionResult as DraftCompletionActionStepBindingsValue_ActionResult,
        DraftCompletionActionStepBindingsValue_FirstAvailable as DraftCompletionActionStepBindingsValue_FirstAvailable,
        DraftCompletionActionStepRunWhen_IsTruthy as DraftCompletionActionStepRunWhen_IsTruthy,
        DraftCompletionActionStepRunWhen_NotEquals as DraftCompletionActionStepRunWhen_NotEquals,
    )
    from .strategy_run_input_action_value_source_schema import (
        StrategyRunInputActionValueSourceSchema as StrategyRunInputActionValueSourceSchema,
        StrategyRunInputActionValueSourceSchemaType as StrategyRunInputActionValueSourceSchemaType,
    )
    from .strategy_workflow_detail_url_action_value_source_schema import (
        StrategyWorkflowDetailUrlActionValueSourceSchema as StrategyWorkflowDetailUrlActionValueSourceSchema,
        StrategyWorkflowDetailUrlActionValueSourceSchemaType as StrategyWorkflowDetailUrlActionValueSourceSchemaType,
    )
    from .strategy_workflow_context_value_source_schema import (
        StrategyWorkflowContextValueSourceSchema as StrategyWorkflowContextValueSourceSchema,
        StrategyWorkflowContextValueSourceSchemaType as StrategyWorkflowContextValueSourceSchemaType,
    )
    from .strategy_analysis_parameter_action_value_source_schema import (
        StrategyAnalysisParameterActionValueSourceSchema as StrategyAnalysisParameterActionValueSourceSchema,
        StrategyAnalysisParameterActionValueSourceSchemaType as StrategyAnalysisParameterActionValueSourceSchemaType,
    )
    from .strategy_merged_analysis_parameter_action_value_source_schema import (
        StrategyMergedAnalysisParameterActionValueSourceSchema as StrategyMergedAnalysisParameterActionValueSourceSchema,
        StrategyMergedAnalysisParameterActionValueSourceSchemaType as StrategyMergedAnalysisParameterActionValueSourceSchemaType,
    )
    from .strategy_computed_parameter_action_value_source_schema import (
        StrategyComputedParameterActionValueSourceSchema as StrategyComputedParameterActionValueSourceSchema,
        StrategyComputedParameterActionValueSourceSchemaType as StrategyComputedParameterActionValueSourceSchemaType,
    )
    from .strategy_action_result_value_source_schema import (
        StrategyActionResultValueSourceSchema as StrategyActionResultValueSourceSchema,
        StrategyActionResultValueSourceSchemaType as StrategyActionResultValueSourceSchemaType,
    )
    from .strategy_run_metadata_source_schema import (
        StrategyRunMetadataSourceSchema as StrategyRunMetadataSourceSchema,
        StrategyRunMetadataSourceSchemaType as StrategyRunMetadataSourceSchemaType,
    )
    from .field_enum import FieldEnum as FieldEnum
    from .computed_parameter_definition_type_enum import (
        ComputedParameterDefinitionTypeEnum as ComputedParameterDefinitionTypeEnum,
    )
    from .strategy_input_type_enum import StrategyInputTypeEnum as StrategyInputTypeEnum
    from .strategy_manual_trigger_schema import (
        StrategyManualTriggerSchema as StrategyManualTriggerSchema,
        StrategyManualTriggerSchemaType as StrategyManualTriggerSchemaType,
    )
    from .draft_external_event_trigger import (
        DraftExternalEventTrigger as DraftExternalEventTrigger,
        DraftExternalEventTriggerType as DraftExternalEventTriggerType,
        DraftExternalEventTriggerEventId as DraftExternalEventTriggerEventId,
    )
    from .draft_resource_reference import (
        DraftResourceReference as DraftResourceReference,
    )
    from .draft_inbound_entry_channel_enum import (
        DraftInboundEntryChannelEnum as DraftInboundEntryChannelEnum,
    )
    from .strategy_inbound_input_schema import (
        StrategyInboundInputSchema as StrategyInboundInputSchema,
    )
    from .strategy_inbound_input_schema_source_enum import (
        StrategyInboundInputSchemaSourceEnum as StrategyInboundInputSchemaSourceEnum,
    )
    from .strategy_prompt_objective_schema import (
        StrategyPromptObjectiveSchema as StrategyPromptObjectiveSchema,
        StrategyPromptObjectiveSchemaType as StrategyPromptObjectiveSchemaType,
        StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem as StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem,
        StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem_String as StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem_String,
        StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem_Enum as StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem_Enum,
        StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem_Boolean as StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem_Boolean,
        StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem_Number as StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem_Number,
    )
    from .draft_retell_objective import (
        DraftRetellObjective as DraftRetellObjective,
        DraftRetellObjectiveType as DraftRetellObjectiveType,
        DraftRetellObjectiveConnectionId as DraftRetellObjectiveConnectionId,
        DraftRetellObjectiveAgentId as DraftRetellObjectiveAgentId,
        DraftRetellObjectiveAgentVersion as DraftRetellObjectiveAgentVersion,
        DraftRetellObjectiveAgentTag as DraftRetellObjectiveAgentTag,
    )
    from .strategy_number_agent_objective_schema import (
        StrategyNumberAgentObjectiveSchema as StrategyNumberAgentObjectiveSchema,
        StrategyNumberAgentObjectiveSchemaType as StrategyNumberAgentObjectiveSchemaType,
    )
    from .draft_per_channel_objective import (
        DraftPerChannelObjective as DraftPerChannelObjective,
        DraftPerChannelObjectiveType as DraftPerChannelObjectiveType,
        DraftPerChannelObjectiveCall as DraftPerChannelObjectiveCall,
        DraftPerChannelObjectiveChat as DraftPerChannelObjectiveChat,
        DraftPerChannelObjectiveCall_Prompt as DraftPerChannelObjectiveCall_Prompt,
        DraftPerChannelObjectiveCall_RetellAgent as DraftPerChannelObjectiveCall_RetellAgent,
        DraftPerChannelObjectiveCall_NumberAgent as DraftPerChannelObjectiveCall_NumberAgent,
        DraftPerChannelObjectiveChat_Prompt as DraftPerChannelObjectiveChat_Prompt,
        DraftPerChannelObjectiveChat_RetellAgent as DraftPerChannelObjectiveChat_RetellAgent,
        DraftPerChannelObjectiveChat_NumberAgent as DraftPerChannelObjectiveChat_NumberAgent,
    )
    from .strategy_string_post_call_analysis_variable_schema import (
        StrategyStringPostCallAnalysisVariableSchema as StrategyStringPostCallAnalysisVariableSchema,
        StrategyStringPostCallAnalysisVariableSchemaType as StrategyStringPostCallAnalysisVariableSchemaType,
    )
    from .strategy_enum_post_call_analysis_variable_schema import (
        StrategyEnumPostCallAnalysisVariableSchema as StrategyEnumPostCallAnalysisVariableSchema,
        StrategyEnumPostCallAnalysisVariableSchemaType as StrategyEnumPostCallAnalysisVariableSchemaType,
    )
    from .strategy_boolean_post_call_analysis_variable_schema import (
        StrategyBooleanPostCallAnalysisVariableSchema as StrategyBooleanPostCallAnalysisVariableSchema,
        StrategyBooleanPostCallAnalysisVariableSchemaType as StrategyBooleanPostCallAnalysisVariableSchemaType,
    )
    from .strategy_number_post_call_analysis_variable_schema import (
        StrategyNumberPostCallAnalysisVariableSchema as StrategyNumberPostCallAnalysisVariableSchema,
        StrategyNumberPostCallAnalysisVariableSchemaType as StrategyNumberPostCallAnalysisVariableSchemaType,
    )
    from .strategy_analysis_field_setting_schema import (
        StrategyAnalysisFieldSettingSchema as StrategyAnalysisFieldSettingSchema,
    )
    from .strategy_managed_agent_override_schema import (
        StrategyManagedAgentOverrideSchema as StrategyManagedAgentOverrideSchema,
    )
    from .strategy_business_hours_schema import (
        StrategyBusinessHoursSchema as StrategyBusinessHoursSchema,
    )
    from .strategy_contact_hours_schema import (
        StrategyContactHoursSchema as StrategyContactHoursSchema,
    )
    from .strategy_pursuit_destinations_schema import (
        StrategyPursuitDestinationsSchema as StrategyPursuitDestinationsSchema,
    )
    from .draft_senders import (
        DraftSenders as DraftSenders,
        DraftSendersCallPhoneNumberId as DraftSendersCallPhoneNumberId,
        DraftSendersMessagePhoneNumberId as DraftSendersMessagePhoneNumberId,
        DraftSendersMessageTransport as DraftSendersMessageTransport,
        DraftSendersChatPhoneNumberId as DraftSendersChatPhoneNumberId,
        DraftSendersEmailId as DraftSendersEmailId,
        DraftSendersMessageTransport_Wattson as DraftSendersMessageTransport_Wattson,
        DraftSendersMessageTransport_Twilio as DraftSendersMessageTransport_Twilio,
    )
    from .strategy_business_hours_day_schema import (
        StrategyBusinessHoursDaySchema as StrategyBusinessHoursDaySchema,
    )
    from .strategy_weekday_enum import StrategyWeekdayEnum as StrategyWeekdayEnum
    from .strategy_business_hours_window_schema import (
        StrategyBusinessHoursWindowSchema as StrategyBusinessHoursWindowSchema,
    )
    from .strategy_wattson_message_transport_schema import (
        StrategyWattsonMessageTransportSchema as StrategyWattsonMessageTransportSchema,
        StrategyWattsonMessageTransportSchemaProvider as StrategyWattsonMessageTransportSchemaProvider,
    )
    from .draft_twilio_transport import (
        DraftTwilioTransport as DraftTwilioTransport,
        DraftTwilioTransportProvider as DraftTwilioTransportProvider,
        DraftTwilioTransportConnectionId as DraftTwilioTransportConnectionId,
    )
    from .strategy_message_pursuit_step_schema import (
        StrategyMessagePursuitStepSchema as StrategyMessagePursuitStepSchema,
        StrategyMessagePursuitStepSchemaChannel as StrategyMessagePursuitStepSchemaChannel,
    )
    from .strategy_email_pursuit_step_schema import (
        StrategyEmailPursuitStepSchema as StrategyEmailPursuitStepSchema,
        StrategyEmailPursuitStepSchemaChannel as StrategyEmailPursuitStepSchemaChannel,
    )
    from .strategy_call_pursuit_step_schema import (
        StrategyCallPursuitStepSchema as StrategyCallPursuitStepSchema,
        StrategyCallPursuitStepSchemaChannel as StrategyCallPursuitStepSchemaChannel,
    )
    from .strategy_chat_pursuit_step_schema import (
        StrategyChatPursuitStepSchema as StrategyChatPursuitStepSchema,
        StrategyChatPursuitStepSchemaChannel as StrategyChatPursuitStepSchemaChannel,
    )
    from .strategy_pursuit_delay_schema import (
        StrategyPursuitDelaySchema as StrategyPursuitDelaySchema,
        StrategyPursuitDelaySchemaName as StrategyPursuitDelaySchemaName,
    )
    from .time_unit_enum import TimeUnitEnum as TimeUnitEnum
    from .strategy_prompt_fields_schema import (
        StrategyPromptFieldsSchema as StrategyPromptFieldsSchema,
    )
    from .strategy_call_answered_condition_schema import (
        StrategyCallAnsweredConditionSchema as StrategyCallAnsweredConditionSchema,
        StrategyCallAnsweredConditionSchemaType as StrategyCallAnsweredConditionSchemaType,
    )
    from .strategy_sms_reply_received_condition_schema import (
        StrategySmsReplyReceivedConditionSchema as StrategySmsReplyReceivedConditionSchema,
        StrategySmsReplyReceivedConditionSchemaType as StrategySmsReplyReceivedConditionSchemaType,
    )
    from .strategy_reached_voicemail_condition_schema import (
        StrategyReachedVoicemailConditionSchema as StrategyReachedVoicemailConditionSchema,
        StrategyReachedVoicemailConditionSchemaType as StrategyReachedVoicemailConditionSchemaType,
    )
    from .strategy_chat_ended_condition_schema import (
        StrategyChatEndedConditionSchema as StrategyChatEndedConditionSchema,
        StrategyChatEndedConditionSchemaType as StrategyChatEndedConditionSchemaType,
    )
    from .strategy_user_responded_condition_schema import (
        StrategyUserRespondedConditionSchema as StrategyUserRespondedConditionSchema,
        StrategyUserRespondedConditionSchemaType as StrategyUserRespondedConditionSchemaType,
    )
    from .strategy_incoming_chat_received_condition_schema import (
        StrategyIncomingChatReceivedConditionSchema as StrategyIncomingChatReceivedConditionSchema,
        StrategyIncomingChatReceivedConditionSchemaType as StrategyIncomingChatReceivedConditionSchemaType,
    )
    from .strategy_incoming_call_received_condition_schema import (
        StrategyIncomingCallReceivedConditionSchema as StrategyIncomingCallReceivedConditionSchema,
        StrategyIncomingCallReceivedConditionSchemaType as StrategyIncomingCallReceivedConditionSchemaType,
    )
    from .strategy_analysis_parameter_condition_schema import (
        StrategyAnalysisParameterConditionSchema as StrategyAnalysisParameterConditionSchema,
        StrategyAnalysisParameterConditionSchemaType as StrategyAnalysisParameterConditionSchemaType,
    )
    from .draft_external_event_condition import (
        DraftExternalEventCondition as DraftExternalEventCondition,
        DraftExternalEventConditionType as DraftExternalEventConditionType,
        DraftExternalEventConditionEventId as DraftExternalEventConditionEventId,
    )
    from .strategy_analysis_parameter_condition_schema_operator_enum import (
        StrategyAnalysisParameterConditionSchemaOperatorEnum as StrategyAnalysisParameterConditionSchemaOperatorEnum,
    )
    from .comparison_mode_enum import ComparisonModeEnum as ComparisonModeEnum
    from .strategy_external_event_correlation_schema import (
        StrategyExternalEventCorrelationSchema as StrategyExternalEventCorrelationSchema,
    )
    from .strategy_cancellation_condition_schema import (
        StrategyCancellationConditionSchema as StrategyCancellationConditionSchema,
    )
    from .strategy_cancellation_condition_schema_type_enum import (
        StrategyCancellationConditionSchemaTypeEnum as StrategyCancellationConditionSchemaTypeEnum,
    )
    from .strategy_cancellation_condition_schema_mode_enum import (
        StrategyCancellationConditionSchemaModeEnum as StrategyCancellationConditionSchemaModeEnum,
    )
    from .strategy_completion_timeout_schema import (
        StrategyCompletionTimeoutSchema as StrategyCompletionTimeoutSchema,
        StrategyCompletionTimeoutSchemaName as StrategyCompletionTimeoutSchemaName,
    )
    from .type3f9enum import Type3f9Enum as Type3f9Enum
    from .draft_http_options import (
        DraftHttpOptions as DraftHttpOptions,
        DraftHttpOptionsConnectionId as DraftHttpOptionsConnectionId,
    )
    from .strategy_action_follow_up_schema import (
        StrategyActionFollowUpSchema as StrategyActionFollowUpSchema,
    )
    from .strategy_action_delay_schema import (
        StrategyActionDelaySchema as StrategyActionDelaySchema,
        StrategyActionDelaySchemaName as StrategyActionDelaySchemaName,
    )
    from .strategy_action_retry_policy_schema import (
        StrategyActionRetryPolicySchema as StrategyActionRetryPolicySchema,
    )
    from .body_format_enum import BodyFormatEnum as BodyFormatEnum
    from .strategy_information_action_value_source_schema import (
        StrategyInformationActionValueSourceSchema as StrategyInformationActionValueSourceSchema,
        StrategyInformationActionValueSourceSchemaType as StrategyInformationActionValueSourceSchemaType,
    )
    from .strategy_literal_action_value_source_schema import (
        StrategyLiteralActionValueSourceSchema as StrategyLiteralActionValueSourceSchema,
        StrategyLiteralActionValueSourceSchemaType as StrategyLiteralActionValueSourceSchemaType,
    )
    from .strategy_template_action_value_source_schema import (
        StrategyTemplateActionValueSourceSchema as StrategyTemplateActionValueSourceSchema,
        StrategyTemplateActionValueSourceSchemaType as StrategyTemplateActionValueSourceSchemaType,
        StrategyTemplateActionValueSourceSchemaBindingsValue as StrategyTemplateActionValueSourceSchemaBindingsValue,
        StrategyTemplateActionValueSourceSchemaBindingsValue_RunInput as StrategyTemplateActionValueSourceSchemaBindingsValue_RunInput,
        StrategyTemplateActionValueSourceSchemaBindingsValue_WorkflowDetailUrl as StrategyTemplateActionValueSourceSchemaBindingsValue_WorkflowDetailUrl,
        StrategyTemplateActionValueSourceSchemaBindingsValue_WorkflowContext as StrategyTemplateActionValueSourceSchemaBindingsValue_WorkflowContext,
        StrategyTemplateActionValueSourceSchemaBindingsValue_AnalysisParameter as StrategyTemplateActionValueSourceSchemaBindingsValue_AnalysisParameter,
        StrategyTemplateActionValueSourceSchemaBindingsValue_MergedAnalysisParameter as StrategyTemplateActionValueSourceSchemaBindingsValue_MergedAnalysisParameter,
        StrategyTemplateActionValueSourceSchemaBindingsValue_ComputedParameter as StrategyTemplateActionValueSourceSchemaBindingsValue_ComputedParameter,
        StrategyTemplateActionValueSourceSchemaBindingsValue_ActionResult as StrategyTemplateActionValueSourceSchemaBindingsValue_ActionResult,
        StrategyTemplateActionValueSourceSchemaBindingsValue_FirstAvailable as StrategyTemplateActionValueSourceSchemaBindingsValue_FirstAvailable,
    )
    from .strategy_json_template_action_value_source_schema import (
        StrategyJsonTemplateActionValueSourceSchema as StrategyJsonTemplateActionValueSourceSchema,
        StrategyJsonTemplateActionValueSourceSchemaType as StrategyJsonTemplateActionValueSourceSchemaType,
        StrategyJsonTemplateActionValueSourceSchemaBindingsValue as StrategyJsonTemplateActionValueSourceSchemaBindingsValue,
        StrategyJsonTemplateActionValueSourceSchemaBindingsValue_RunInput as StrategyJsonTemplateActionValueSourceSchemaBindingsValue_RunInput,
        StrategyJsonTemplateActionValueSourceSchemaBindingsValue_WorkflowDetailUrl as StrategyJsonTemplateActionValueSourceSchemaBindingsValue_WorkflowDetailUrl,
        StrategyJsonTemplateActionValueSourceSchemaBindingsValue_WorkflowContext as StrategyJsonTemplateActionValueSourceSchemaBindingsValue_WorkflowContext,
        StrategyJsonTemplateActionValueSourceSchemaBindingsValue_AnalysisParameter as StrategyJsonTemplateActionValueSourceSchemaBindingsValue_AnalysisParameter,
        StrategyJsonTemplateActionValueSourceSchemaBindingsValue_MergedAnalysisParameter as StrategyJsonTemplateActionValueSourceSchemaBindingsValue_MergedAnalysisParameter,
        StrategyJsonTemplateActionValueSourceSchemaBindingsValue_ComputedParameter as StrategyJsonTemplateActionValueSourceSchemaBindingsValue_ComputedParameter,
        StrategyJsonTemplateActionValueSourceSchemaBindingsValue_ActionResult as StrategyJsonTemplateActionValueSourceSchemaBindingsValue_ActionResult,
        StrategyJsonTemplateActionValueSourceSchemaBindingsValue_FirstAvailable as StrategyJsonTemplateActionValueSourceSchemaBindingsValue_FirstAvailable,
    )
    from .strategy_first_available_action_value_source_schema import (
        StrategyFirstAvailableActionValueSourceSchema as StrategyFirstAvailableActionValueSourceSchema,
        StrategyFirstAvailableActionValueSourceSchemaType as StrategyFirstAvailableActionValueSourceSchemaType,
        StrategyFirstAvailableActionValueSourceSchemaSourcesItem as StrategyFirstAvailableActionValueSourceSchemaSourcesItem,
        StrategyFirstAvailableActionValueSourceSchemaSourcesItem_Information as StrategyFirstAvailableActionValueSourceSchemaSourcesItem_Information,
        StrategyFirstAvailableActionValueSourceSchemaSourcesItem_RunInput as StrategyFirstAvailableActionValueSourceSchemaSourcesItem_RunInput,
        StrategyFirstAvailableActionValueSourceSchemaSourcesItem_WorkflowDetailUrl as StrategyFirstAvailableActionValueSourceSchemaSourcesItem_WorkflowDetailUrl,
        StrategyFirstAvailableActionValueSourceSchemaSourcesItem_WorkflowContext as StrategyFirstAvailableActionValueSourceSchemaSourcesItem_WorkflowContext,
        StrategyFirstAvailableActionValueSourceSchemaSourcesItem_Literal as StrategyFirstAvailableActionValueSourceSchemaSourcesItem_Literal,
        StrategyFirstAvailableActionValueSourceSchemaSourcesItem_Template as StrategyFirstAvailableActionValueSourceSchemaSourcesItem_Template,
        StrategyFirstAvailableActionValueSourceSchemaSourcesItem_JsonTemplate as StrategyFirstAvailableActionValueSourceSchemaSourcesItem_JsonTemplate,
        StrategyFirstAvailableActionValueSourceSchemaSourcesItem_AnalysisParameter as StrategyFirstAvailableActionValueSourceSchemaSourcesItem_AnalysisParameter,
        StrategyFirstAvailableActionValueSourceSchemaSourcesItem_MergedAnalysisParameter as StrategyFirstAvailableActionValueSourceSchemaSourcesItem_MergedAnalysisParameter,
        StrategyFirstAvailableActionValueSourceSchemaSourcesItem_ComputedParameter as StrategyFirstAvailableActionValueSourceSchemaSourcesItem_ComputedParameter,
        StrategyFirstAvailableActionValueSourceSchemaSourcesItem_ActionResult as StrategyFirstAvailableActionValueSourceSchemaSourcesItem_ActionResult,
    )
    from .strategy_list_action_value_source_schema import (
        StrategyListActionValueSourceSchema as StrategyListActionValueSourceSchema,
        StrategyListActionValueSourceSchemaType as StrategyListActionValueSourceSchemaType,
        StrategyListActionValueSourceSchemaItemsItem as StrategyListActionValueSourceSchemaItemsItem,
        StrategyListActionValueSourceSchemaItemsItem_Information as StrategyListActionValueSourceSchemaItemsItem_Information,
        StrategyListActionValueSourceSchemaItemsItem_RunInput as StrategyListActionValueSourceSchemaItemsItem_RunInput,
        StrategyListActionValueSourceSchemaItemsItem_WorkflowDetailUrl as StrategyListActionValueSourceSchemaItemsItem_WorkflowDetailUrl,
        StrategyListActionValueSourceSchemaItemsItem_WorkflowContext as StrategyListActionValueSourceSchemaItemsItem_WorkflowContext,
        StrategyListActionValueSourceSchemaItemsItem_Literal as StrategyListActionValueSourceSchemaItemsItem_Literal,
        StrategyListActionValueSourceSchemaItemsItem_Template as StrategyListActionValueSourceSchemaItemsItem_Template,
        StrategyListActionValueSourceSchemaItemsItem_JsonTemplate as StrategyListActionValueSourceSchemaItemsItem_JsonTemplate,
        StrategyListActionValueSourceSchemaItemsItem_AnalysisParameter as StrategyListActionValueSourceSchemaItemsItem_AnalysisParameter,
        StrategyListActionValueSourceSchemaItemsItem_MergedAnalysisParameter as StrategyListActionValueSourceSchemaItemsItem_MergedAnalysisParameter,
        StrategyListActionValueSourceSchemaItemsItem_ComputedParameter as StrategyListActionValueSourceSchemaItemsItem_ComputedParameter,
        StrategyListActionValueSourceSchemaItemsItem_ActionResult as StrategyListActionValueSourceSchemaItemsItem_ActionResult,
        StrategyListActionValueSourceSchemaItemsItem_FirstAvailable as StrategyListActionValueSourceSchemaItemsItem_FirstAvailable,
    )
    from .strategy_first_available_information_binding_schema import (
        StrategyFirstAvailableInformationBindingSchema as StrategyFirstAvailableInformationBindingSchema,
        StrategyFirstAvailableInformationBindingSchemaType as StrategyFirstAvailableInformationBindingSchemaType,
        StrategyFirstAvailableInformationBindingSchemaSourcesItem as StrategyFirstAvailableInformationBindingSchemaSourcesItem,
        StrategyFirstAvailableInformationBindingSchemaSourcesItem_RunInput as StrategyFirstAvailableInformationBindingSchemaSourcesItem_RunInput,
        StrategyFirstAvailableInformationBindingSchemaSourcesItem_WorkflowDetailUrl as StrategyFirstAvailableInformationBindingSchemaSourcesItem_WorkflowDetailUrl,
        StrategyFirstAvailableInformationBindingSchemaSourcesItem_WorkflowContext as StrategyFirstAvailableInformationBindingSchemaSourcesItem_WorkflowContext,
        StrategyFirstAvailableInformationBindingSchemaSourcesItem_AnalysisParameter as StrategyFirstAvailableInformationBindingSchemaSourcesItem_AnalysisParameter,
        StrategyFirstAvailableInformationBindingSchemaSourcesItem_MergedAnalysisParameter as StrategyFirstAvailableInformationBindingSchemaSourcesItem_MergedAnalysisParameter,
        StrategyFirstAvailableInformationBindingSchemaSourcesItem_ComputedParameter as StrategyFirstAvailableInformationBindingSchemaSourcesItem_ComputedParameter,
        StrategyFirstAvailableInformationBindingSchemaSourcesItem_ActionResult as StrategyFirstAvailableInformationBindingSchemaSourcesItem_ActionResult,
    )
    from .strategy_action_truth_condition_schema import (
        StrategyActionTruthConditionSchema as StrategyActionTruthConditionSchema,
        StrategyActionTruthConditionSchemaSource as StrategyActionTruthConditionSchemaSource,
        StrategyActionTruthConditionSchemaSource_Information as StrategyActionTruthConditionSchemaSource_Information,
        StrategyActionTruthConditionSchemaSource_RunInput as StrategyActionTruthConditionSchemaSource_RunInput,
        StrategyActionTruthConditionSchemaSource_WorkflowDetailUrl as StrategyActionTruthConditionSchemaSource_WorkflowDetailUrl,
        StrategyActionTruthConditionSchemaSource_WorkflowContext as StrategyActionTruthConditionSchemaSource_WorkflowContext,
        StrategyActionTruthConditionSchemaSource_Literal as StrategyActionTruthConditionSchemaSource_Literal,
        StrategyActionTruthConditionSchemaSource_Template as StrategyActionTruthConditionSchemaSource_Template,
        StrategyActionTruthConditionSchemaSource_JsonTemplate as StrategyActionTruthConditionSchemaSource_JsonTemplate,
        StrategyActionTruthConditionSchemaSource_AnalysisParameter as StrategyActionTruthConditionSchemaSource_AnalysisParameter,
        StrategyActionTruthConditionSchemaSource_MergedAnalysisParameter as StrategyActionTruthConditionSchemaSource_MergedAnalysisParameter,
        StrategyActionTruthConditionSchemaSource_ComputedParameter as StrategyActionTruthConditionSchemaSource_ComputedParameter,
        StrategyActionTruthConditionSchemaSource_ActionResult as StrategyActionTruthConditionSchemaSource_ActionResult,
    )
    from .strategy_action_comparison_condition_schema import (
        StrategyActionComparisonConditionSchema as StrategyActionComparisonConditionSchema,
        StrategyActionComparisonConditionSchemaSource as StrategyActionComparisonConditionSchemaSource,
        StrategyActionComparisonConditionSchemaSource_Information as StrategyActionComparisonConditionSchemaSource_Information,
        StrategyActionComparisonConditionSchemaSource_RunInput as StrategyActionComparisonConditionSchemaSource_RunInput,
        StrategyActionComparisonConditionSchemaSource_WorkflowDetailUrl as StrategyActionComparisonConditionSchemaSource_WorkflowDetailUrl,
        StrategyActionComparisonConditionSchemaSource_WorkflowContext as StrategyActionComparisonConditionSchemaSource_WorkflowContext,
        StrategyActionComparisonConditionSchemaSource_Literal as StrategyActionComparisonConditionSchemaSource_Literal,
        StrategyActionComparisonConditionSchemaSource_Template as StrategyActionComparisonConditionSchemaSource_Template,
        StrategyActionComparisonConditionSchemaSource_JsonTemplate as StrategyActionComparisonConditionSchemaSource_JsonTemplate,
        StrategyActionComparisonConditionSchemaSource_AnalysisParameter as StrategyActionComparisonConditionSchemaSource_AnalysisParameter,
        StrategyActionComparisonConditionSchemaSource_MergedAnalysisParameter as StrategyActionComparisonConditionSchemaSource_MergedAnalysisParameter,
        StrategyActionComparisonConditionSchemaSource_ComputedParameter as StrategyActionComparisonConditionSchemaSource_ComputedParameter,
        StrategyActionComparisonConditionSchemaSource_ActionResult as StrategyActionComparisonConditionSchemaSource_ActionResult,
    )
    from .strategy_action_truth_condition_schema_operator_enum import (
        StrategyActionTruthConditionSchemaOperatorEnum as StrategyActionTruthConditionSchemaOperatorEnum,
    )
    from .strategy_action_comparison_condition_schema_operator_enum import (
        StrategyActionComparisonConditionSchemaOperatorEnum as StrategyActionComparisonConditionSchemaOperatorEnum,
    )
    from .draft_setup_resource import (
        DraftSetupResource as DraftSetupResource,
        DraftSetupResourceProvider as DraftSetupResourceProvider,
        DraftSetupResourceChannel as DraftSetupResourceChannel,
        DraftSetupResourceChoice as DraftSetupResourceChoice,
        DraftSetupResourceErrorCode as DraftSetupResourceErrorCode,
        DraftSetupResourceChoice_Existing as DraftSetupResourceChoice_Existing,
        DraftSetupResourceChoice_Create as DraftSetupResourceChoice_Create,
        DraftSetupResourceChoice_Later as DraftSetupResourceChoice_Later,
    )
    from .recipe_input_field import RecipeInputField as RecipeInputField
    from .resolved_setup_reference import (
        ResolvedSetupReference as ResolvedSetupReference,
        ResolvedSetupReferencePathItem as ResolvedSetupReferencePathItem,
        ResolvedSetupReferenceResourceId as ResolvedSetupReferenceResourceId,
    )
    from .kind_d4c_enum import KindD4cEnum as KindD4cEnum
    from .recipe_capability_definition import (
        RecipeCapabilityDefinition as RecipeCapabilityDefinition,
    )
    from .provider345enum import Provider345Enum as Provider345Enum
    from .blank_enum import BlankEnum as BlankEnum
    from .channel1f2enum import Channel1f2Enum as Channel1f2Enum
    from .recipe_property_policy import RecipePropertyPolicy as RecipePropertyPolicy
    from .mode_fa9enum import ModeFa9Enum as ModeFa9Enum
    from .existing_resource_choice import (
        ExistingResourceChoice as ExistingResourceChoice,
        ExistingResourceChoiceMode as ExistingResourceChoiceMode,
    )
    from .create_resource_choice import (
        CreateResourceChoice as CreateResourceChoice,
        CreateResourceChoiceMode as CreateResourceChoiceMode,
    )
    from .later_resource_choice import (
        LaterResourceChoice as LaterResourceChoice,
        LaterResourceChoiceMode as LaterResourceChoiceMode,
    )
    from .error_code_enum import ErrorCodeEnum as ErrorCodeEnum
    from .public_automation_input import PublicAutomationInput as PublicAutomationInput
    from .public_automation_input_type_enum import (
        PublicAutomationInputTypeEnum as PublicAutomationInputTypeEnum,
    )
    from .strategy_activation_dependency import (
        StrategyActivationDependency as StrategyActivationDependency,
    )
    from .strategy_validation_warning import (
        StrategyValidationWarning as StrategyValidationWarning,
    )
    from .kind0fb_enum import Kind0fbEnum as Kind0fbEnum
    from .bulk_run_spacing import BulkRunSpacing as BulkRunSpacing
    from .bulk_run_row import BulkRunRow as BulkRunRow
    from .bulk_run_spacing_mode_enum import (
        BulkRunSpacingModeEnum as BulkRunSpacingModeEnum,
    )
    from .public_bulk_run_result_row import (
        PublicBulkRunResultRow as PublicBulkRunResultRow,
    )
    from .public_bulk_run_preview_row import (
        PublicBulkRunPreviewRow as PublicBulkRunPreviewRow,
    )
    from .configuration_publication_status import (
        ConfigurationPublicationStatus as ConfigurationPublicationStatus,
    )
    from .strategy_configuration import StrategyConfiguration as StrategyConfiguration
    from .configuration_publisher import (
        ConfigurationPublisher as ConfigurationPublisher,
    )
    from .configuration_publication_status_status_enum import (
        ConfigurationPublicationStatusStatusEnum as ConfigurationPublicationStatusStatusEnum,
    )
    from .configuration_blocker import ConfigurationBlocker as ConfigurationBlocker
    from .configuration_dependency import (
        ConfigurationDependency as ConfigurationDependency,
    )
    from .status572enum import Status572Enum as Status572Enum
    from .recipe_slot import (
        RecipeSlot as RecipeSlot,
        RecipeSlotProvider as RecipeSlotProvider,
        RecipeSlotChannel as RecipeSlotChannel,
    )
    from .incoming_analysis_field import IncomingAnalysisField as IncomingAnalysisField
    from .strategy_capability_app_projection import (
        StrategyCapabilityAppProjection as StrategyCapabilityAppProjection,
    )
    from .strategy_capability_projection import (
        StrategyCapabilityProjection as StrategyCapabilityProjection,
    )
    from .required_dispatch_channels_any_of_enum import (
        RequiredDispatchChannelsAnyOfEnum as RequiredDispatchChannelsAnyOfEnum,
    )
    from .strategy_capability_property_projection import (
        StrategyCapabilityPropertyProjection as StrategyCapabilityPropertyProjection,
    )
    from .secret_enum import SecretEnum as SecretEnum
    from .strategy_capability_property_bundle_projection import (
        StrategyCapabilityPropertyBundleProjection as StrategyCapabilityPropertyBundleProjection,
    )
    from .options_status_enum import OptionsStatusEnum as OptionsStatusEnum
    from .strategy_capability_option_projection import (
        StrategyCapabilityOptionProjection as StrategyCapabilityOptionProjection,
    )
    from .strategy_capability_provider_projection import (
        StrategyCapabilityProviderProjection as StrategyCapabilityProviderProjection,
    )
    from .communication_record_status_enum import (
        CommunicationRecordStatusEnum as CommunicationRecordStatusEnum,
    )
    from .communication_channel_enum import (
        CommunicationChannelEnum as CommunicationChannelEnum,
    )
    from .direction_enum import DirectionEnum as DirectionEnum
    from .communication_record_content import (
        CommunicationRecordContent as CommunicationRecordContent,
    )
    from .conversation_provider import ConversationProvider as ConversationProvider
    from .conversation_outcomes import ConversationOutcomes as ConversationOutcomes
    from .communication_delivery import CommunicationDelivery as CommunicationDelivery
    from .communication_analysis_reference import (
        CommunicationAnalysisReference as CommunicationAnalysisReference,
    )
    from .transcript_content import TranscriptContent as TranscriptContent
    from .message_content import MessageContent as MessageContent
    from .email_content import EmailContent as EmailContent
    from .transcript_turn import TranscriptTurn as TranscriptTurn
    from .role_enum import RoleEnum as RoleEnum
    from .conversation_provider_type_enum import (
        ConversationProviderTypeEnum as ConversationProviderTypeEnum,
    )
    from .event_enum import EventEnum as EventEnum
    from .conversation_provider_status_enum import (
        ConversationProviderStatusEnum as ConversationProviderStatusEnum,
    )
    from .disconnection_reason_enum import (
        DisconnectionReasonEnum as DisconnectionReasonEnum,
    )
    from .conversation_provider_analysis import (
        ConversationProviderAnalysis as ConversationProviderAnalysis,
    )
    from .user_sentiment_enum import UserSentimentEnum as UserSentimentEnum
    from .communication_delivery_status_enum import (
        CommunicationDeliveryStatusEnum as CommunicationDeliveryStatusEnum,
    )
    from .public_configured_capability_kind_enum import (
        PublicConfiguredCapabilityKindEnum as PublicConfiguredCapabilityKindEnum,
    )
    from .status815enum import Status815Enum as Status815Enum
    from .configured_capability_input_property import (
        ConfiguredCapabilityInputProperty as ConfiguredCapabilityInputProperty,
    )
    from .provider_enum import ProviderEnum as ProviderEnum
    from .environment_enum import EnvironmentEnum as EnvironmentEnum
    from .public_connection_status_enum import (
        PublicConnectionStatusEnum as PublicConnectionStatusEnum,
    )
    from .public_connection_create_provider_enum import (
        PublicConnectionCreateProviderEnum as PublicConnectionCreateProviderEnum,
    )
    from .native_connection_config import (
        NativeConnectionConfig as NativeConnectionConfig,
    )
    from .native_connection_config_mode_enum import (
        NativeConnectionConfigModeEnum as NativeConnectionConfigModeEnum,
    )
    from .placement_enum import PlacementEnum as PlacementEnum
    from .api_config_validator import ApiConfigValidator as ApiConfigValidator
    from .autotask_task_note_config import (
        AutotaskTaskNoteConfig as AutotaskTaskNoteConfig,
    )
    from .autotask_create_ticket_config import (
        AutotaskCreateTicketConfig as AutotaskCreateTicketConfig,
    )
    from .autotask_load_additional_data_config import (
        AutotaskLoadAdditionalDataConfig as AutotaskLoadAdditionalDataConfig,
    )
    from .autotask_fallback_field_map import (
        AutotaskFallbackFieldMap as AutotaskFallbackFieldMap,
    )
    from .autotask_priority_rule import AutotaskPriorityRule as AutotaskPriorityRule
    from .access_key_identity import AccessKeyIdentity as AccessKeyIdentity
    from .public_deployment import PublicDeployment as PublicDeployment
    from .scope_enum import ScopeEnum as ScopeEnum
    from .tremi_environment_name_enum import (
        TremiEnvironmentNameEnum as TremiEnvironmentNameEnum,
    )
    from .pipedream_catalog_app import PipedreamCatalogApp as PipedreamCatalogApp
    from .pipedream_catalog_category import (
        PipedreamCatalogCategory as PipedreamCatalogCategory,
    )
    from .auth_type_enum import AuthTypeEnum as AuthTypeEnum
    from .pipedream_connect_session_status_status_enum import (
        PipedreamConnectSessionStatusStatusEnum as PipedreamConnectSessionStatusStatusEnum,
    )
    from .strategy_recipe_schema import StrategyRecipeSchema as StrategyRecipeSchema
    from .format_version_enum import FormatVersionEnum as FormatVersionEnum
    from .audience_enum import AudienceEnum as AudienceEnum
    from .recipe_connection_requirement import (
        RecipeConnectionRequirement as RecipeConnectionRequirement,
    )
    from .strategy_connection_provider_enum import (
        StrategyConnectionProviderEnum as StrategyConnectionProviderEnum,
    )
    from .recipe_setup_choices import (
        RecipeSetupChoices as RecipeSetupChoices,
        RecipeSetupChoicesResourcesValue as RecipeSetupChoicesResourcesValue,
        RecipeSetupChoicesResourcesValue_Existing as RecipeSetupChoicesResourcesValue_Existing,
        RecipeSetupChoicesResourcesValue_Create as RecipeSetupChoicesResourcesValue_Create,
        RecipeSetupChoicesResourcesValue_Later as RecipeSetupChoicesResourcesValue_Later,
    )
    from .recipe_setup_issue import RecipeSetupIssue as RecipeSetupIssue
    from .accepted_strategy_version_state_enum import (
        AcceptedStrategyVersionStateEnum as AcceptedStrategyVersionStateEnum,
    )
    from .communication_run_status_enum import (
        CommunicationRunStatusEnum as CommunicationRunStatusEnum,
    )
    from .public_run_group_row import PublicRunGroupRow as PublicRunGroupRow
    from .pursuit_status_enum import PursuitStatusEnum as PursuitStatusEnum
    from .strategy_run_acknowledgment_state import (
        StrategyRunAcknowledgmentState as StrategyRunAcknowledgmentState,
    )
    from .public_run_review_controls import (
        PublicRunReviewControls as PublicRunReviewControls,
    )
    from .strategy_analysis_result import (
        StrategyAnalysisResult as StrategyAnalysisResult,
    )
    from .strategy_merged_analysis_result import (
        StrategyMergedAnalysisResult as StrategyMergedAnalysisResult,
    )
    from .strategy_computed_result import (
        StrategyComputedResult as StrategyComputedResult,
    )
    from .strategy_analysis_result_channel_enum import (
        StrategyAnalysisResultChannelEnum as StrategyAnalysisResultChannelEnum,
    )
    from .definitions_status_enum import DefinitionsStatusEnum as DefinitionsStatusEnum
    from .strategy_analysis_parameter import (
        StrategyAnalysisParameter as StrategyAnalysisParameter,
    )
    from .analysis_definition import AnalysisDefinition as AnalysisDefinition
    from .analysis_correction_history import (
        AnalysisCorrectionHistory as AnalysisCorrectionHistory,
    )
    from .analysis_definition_type_enum import (
        AnalysisDefinitionTypeEnum as AnalysisDefinitionTypeEnum,
    )
    from .analysis_definition_source_enum import (
        AnalysisDefinitionSourceEnum as AnalysisDefinitionSourceEnum,
    )
    from .strategy_merged_analysis_parameter import (
        StrategyMergedAnalysisParameter as StrategyMergedAnalysisParameter,
    )
    from .merged_analysis_source import MergedAnalysisSource as MergedAnalysisSource
    from .strategy_computed_parameter import (
        StrategyComputedParameter as StrategyComputedParameter,
    )
    from .strategy_analysis_change import (
        StrategyAnalysisChange as StrategyAnalysisChange,
    )
    from .strategy_analysis_addition import (
        StrategyAnalysisAddition as StrategyAnalysisAddition,
    )
    from .strategy_merged_analysis_addition import (
        StrategyMergedAnalysisAddition as StrategyMergedAnalysisAddition,
    )
    from .type394enum import Type394Enum as Type394Enum
    from .public_run_dispatch import PublicRunDispatch as PublicRunDispatch
    from .public_run_dispatch_status_enum import (
        PublicRunDispatchStatusEnum as PublicRunDispatchStatusEnum,
    )
    from .communication_attempt import CommunicationAttempt as CommunicationAttempt
    from .api_error_detail import (
        ApiErrorDetail as ApiErrorDetail,
        ApiErrorDetailData as ApiErrorDetailData,
    )
    from .public_api_suspension_error import (
        PublicApiSuspensionError as PublicApiSuspensionError,
        PublicApiSuspensionErrorCode as PublicApiSuspensionErrorCode,
        PublicApiSuspensionErrorData as PublicApiSuspensionErrorData,
    )
    from .actions_rerun_create_bad_request_response import (
        ActionsRerunCreateBadRequestResponse as ActionsRerunCreateBadRequestResponse,
        ActionsRerunCreateBadRequestResponseDetail as ActionsRerunCreateBadRequestResponseDetail,
        ActionsRerunCreateBadRequestResponseData as ActionsRerunCreateBadRequestResponseData,
    )
    from .actions_rerun_create_forbidden_response import (
        ActionsRerunCreateForbiddenResponse as ActionsRerunCreateForbiddenResponse,
        ActionsRerunCreateForbiddenResponseData as ActionsRerunCreateForbiddenResponseData,
    )
    from .actions_rerun_create_service_unavailable_response import (
        ActionsRerunCreateServiceUnavailableResponse as ActionsRerunCreateServiceUnavailableResponse,
        ActionsRerunCreateServiceUnavailableResponseData as ActionsRerunCreateServiceUnavailableResponseData,
    )
    from .actions_resume_create_bad_request_response import (
        ActionsResumeCreateBadRequestResponse as ActionsResumeCreateBadRequestResponse,
        ActionsResumeCreateBadRequestResponseData as ActionsResumeCreateBadRequestResponseData,
    )
    from .actions_resume_create_forbidden_response import (
        ActionsResumeCreateForbiddenResponse as ActionsResumeCreateForbiddenResponse,
        ActionsResumeCreateForbiddenResponseData as ActionsResumeCreateForbiddenResponseData,
    )
    from .action_replacement_error import (
        ActionReplacementError as ActionReplacementError,
        ActionReplacementErrorData as ActionReplacementErrorData,
    )
    from .actions_skip_create_forbidden_response import (
        ActionsSkipCreateForbiddenResponse as ActionsSkipCreateForbiddenResponse,
        ActionsSkipCreateForbiddenResponseData as ActionsSkipCreateForbiddenResponseData,
    )
    from .automations_list_bad_request_response import (
        AutomationsListBadRequestResponse as AutomationsListBadRequestResponse,
        AutomationsListBadRequestResponseData as AutomationsListBadRequestResponseData,
    )
    from .automations_list_forbidden_response import (
        AutomationsListForbiddenResponse as AutomationsListForbiddenResponse,
        AutomationsListForbiddenResponseData as AutomationsListForbiddenResponseData,
    )
    from .automations_create_bad_request_response import (
        AutomationsCreateBadRequestResponse as AutomationsCreateBadRequestResponse,
        AutomationsCreateBadRequestResponseData as AutomationsCreateBadRequestResponseData,
    )
    from .automations_create_forbidden_response import (
        AutomationsCreateForbiddenResponse as AutomationsCreateForbiddenResponse,
        AutomationsCreateForbiddenResponseData as AutomationsCreateForbiddenResponseData,
    )
    from .automations_partial_update_bad_request_response import (
        AutomationsPartialUpdateBadRequestResponse as AutomationsPartialUpdateBadRequestResponse,
        AutomationsPartialUpdateBadRequestResponseData as AutomationsPartialUpdateBadRequestResponseData,
    )
    from .automations_partial_update_forbidden_response import (
        AutomationsPartialUpdateForbiddenResponse as AutomationsPartialUpdateForbiddenResponse,
        AutomationsPartialUpdateForbiddenResponseData as AutomationsPartialUpdateForbiddenResponseData,
    )
    from .automations_activation_preflight_retrieve_bad_request_response import (
        AutomationsActivationPreflightRetrieveBadRequestResponse as AutomationsActivationPreflightRetrieveBadRequestResponse,
        AutomationsActivationPreflightRetrieveBadRequestResponseData as AutomationsActivationPreflightRetrieveBadRequestResponseData,
    )
    from .automations_activation_preflight_retrieve_forbidden_response import (
        AutomationsActivationPreflightRetrieveForbiddenResponse as AutomationsActivationPreflightRetrieveForbiddenResponse,
        AutomationsActivationPreflightRetrieveForbiddenResponseData as AutomationsActivationPreflightRetrieveForbiddenResponseData,
    )
    from .automations_bulk_runs_create_bad_request_response import (
        AutomationsBulkRunsCreateBadRequestResponse as AutomationsBulkRunsCreateBadRequestResponse,
        AutomationsBulkRunsCreateBadRequestResponseData as AutomationsBulkRunsCreateBadRequestResponseData,
    )
    from .automations_bulk_runs_create_forbidden_response import (
        AutomationsBulkRunsCreateForbiddenResponse as AutomationsBulkRunsCreateForbiddenResponse,
        AutomationsBulkRunsCreateForbiddenResponseData as AutomationsBulkRunsCreateForbiddenResponseData,
    )
    from .automations_bulk_runs_validate_create_bad_request_response import (
        AutomationsBulkRunsValidateCreateBadRequestResponse as AutomationsBulkRunsValidateCreateBadRequestResponse,
        AutomationsBulkRunsValidateCreateBadRequestResponseData as AutomationsBulkRunsValidateCreateBadRequestResponseData,
    )
    from .automations_bulk_runs_validate_create_forbidden_response import (
        AutomationsBulkRunsValidateCreateForbiddenResponse as AutomationsBulkRunsValidateCreateForbiddenResponse,
        AutomationsBulkRunsValidateCreateForbiddenResponseData as AutomationsBulkRunsValidateCreateForbiddenResponseData,
    )
    from .automations_configuration_retrieve_forbidden_response import (
        AutomationsConfigurationRetrieveForbiddenResponse as AutomationsConfigurationRetrieveForbiddenResponse,
        AutomationsConfigurationRetrieveForbiddenResponseData as AutomationsConfigurationRetrieveForbiddenResponseData,
    )
    from .automations_configuration_update_bad_request_response import (
        AutomationsConfigurationUpdateBadRequestResponse as AutomationsConfigurationUpdateBadRequestResponse,
        AutomationsConfigurationUpdateBadRequestResponseData as AutomationsConfigurationUpdateBadRequestResponseData,
    )
    from .automations_configuration_update_forbidden_response import (
        AutomationsConfigurationUpdateForbiddenResponse as AutomationsConfigurationUpdateForbiddenResponse,
        AutomationsConfigurationUpdateForbiddenResponseData as AutomationsConfigurationUpdateForbiddenResponseData,
    )
    from .automations_configuration_preflight_create_bad_request_response import (
        AutomationsConfigurationPreflightCreateBadRequestResponse as AutomationsConfigurationPreflightCreateBadRequestResponse,
        AutomationsConfigurationPreflightCreateBadRequestResponseData as AutomationsConfigurationPreflightCreateBadRequestResponseData,
    )
    from .automations_configuration_preflight_create_forbidden_response import (
        AutomationsConfigurationPreflightCreateForbiddenResponse as AutomationsConfigurationPreflightCreateForbiddenResponse,
        AutomationsConfigurationPreflightCreateForbiddenResponseData as AutomationsConfigurationPreflightCreateForbiddenResponseData,
    )
    from .automations_configuration_publish_create_bad_request_response import (
        AutomationsConfigurationPublishCreateBadRequestResponse as AutomationsConfigurationPublishCreateBadRequestResponse,
        AutomationsConfigurationPublishCreateBadRequestResponseData as AutomationsConfigurationPublishCreateBadRequestResponseData,
    )
    from .automations_configuration_publish_create_forbidden_response import (
        AutomationsConfigurationPublishCreateForbiddenResponse as AutomationsConfigurationPublishCreateForbiddenResponse,
        AutomationsConfigurationPublishCreateForbiddenResponseData as AutomationsConfigurationPublishCreateForbiddenResponseData,
    )
    from .automations_configuration_versions_retrieve_forbidden_response import (
        AutomationsConfigurationVersionsRetrieveForbiddenResponse as AutomationsConfigurationVersionsRetrieveForbiddenResponse,
        AutomationsConfigurationVersionsRetrieveForbiddenResponseData as AutomationsConfigurationVersionsRetrieveForbiddenResponseData,
    )
    from .automations_disable_create_bad_request_response import (
        AutomationsDisableCreateBadRequestResponse as AutomationsDisableCreateBadRequestResponse,
        AutomationsDisableCreateBadRequestResponseData as AutomationsDisableCreateBadRequestResponseData,
    )
    from .automations_disable_create_forbidden_response import (
        AutomationsDisableCreateForbiddenResponse as AutomationsDisableCreateForbiddenResponse,
        AutomationsDisableCreateForbiddenResponseData as AutomationsDisableCreateForbiddenResponseData,
    )
    from .automations_enable_create_bad_request_response import (
        AutomationsEnableCreateBadRequestResponse as AutomationsEnableCreateBadRequestResponse,
        AutomationsEnableCreateBadRequestResponseData as AutomationsEnableCreateBadRequestResponseData,
    )
    from .automations_enable_create_forbidden_response import (
        AutomationsEnableCreateForbiddenResponse as AutomationsEnableCreateForbiddenResponse,
        AutomationsEnableCreateForbiddenResponseData as AutomationsEnableCreateForbiddenResponseData,
    )
    from .automations_metadata_partial_update_bad_request_response import (
        AutomationsMetadataPartialUpdateBadRequestResponse as AutomationsMetadataPartialUpdateBadRequestResponse,
        AutomationsMetadataPartialUpdateBadRequestResponseData as AutomationsMetadataPartialUpdateBadRequestResponseData,
    )
    from .automations_metadata_partial_update_forbidden_response import (
        AutomationsMetadataPartialUpdateForbiddenResponse as AutomationsMetadataPartialUpdateForbiddenResponse,
        AutomationsMetadataPartialUpdateForbiddenResponseData as AutomationsMetadataPartialUpdateForbiddenResponseData,
    )
    from .automations_runs_create_bad_request_response import (
        AutomationsRunsCreateBadRequestResponse as AutomationsRunsCreateBadRequestResponse,
        AutomationsRunsCreateBadRequestResponseData as AutomationsRunsCreateBadRequestResponseData,
    )
    from .automations_runs_create_forbidden_response import (
        AutomationsRunsCreateForbiddenResponse as AutomationsRunsCreateForbiddenResponse,
        AutomationsRunsCreateForbiddenResponseData as AutomationsRunsCreateForbiddenResponseData,
    )
    from .automations_setup_options_create_bad_request_response import (
        AutomationsSetupOptionsCreateBadRequestResponse as AutomationsSetupOptionsCreateBadRequestResponse,
        AutomationsSetupOptionsCreateBadRequestResponseData as AutomationsSetupOptionsCreateBadRequestResponseData,
    )
    from .automations_setup_options_create_forbidden_response import (
        AutomationsSetupOptionsCreateForbiddenResponse as AutomationsSetupOptionsCreateForbiddenResponse,
        AutomationsSetupOptionsCreateForbiddenResponseData as AutomationsSetupOptionsCreateForbiddenResponseData,
    )
    from .automations_validate_create_bad_request_response import (
        AutomationsValidateCreateBadRequestResponse as AutomationsValidateCreateBadRequestResponse,
        AutomationsValidateCreateBadRequestResponseData as AutomationsValidateCreateBadRequestResponseData,
    )
    from .automations_validate_create_forbidden_response import (
        AutomationsValidateCreateForbiddenResponse as AutomationsValidateCreateForbiddenResponse,
        AutomationsValidateCreateForbiddenResponseData as AutomationsValidateCreateForbiddenResponseData,
    )
    from .capabilities_apps_retrieve_bad_request_response import (
        CapabilitiesAppsRetrieveBadRequestResponse as CapabilitiesAppsRetrieveBadRequestResponse,
        CapabilitiesAppsRetrieveBadRequestResponseData as CapabilitiesAppsRetrieveBadRequestResponseData,
    )
    from .capabilities_apps_retrieve_forbidden_response import (
        CapabilitiesAppsRetrieveForbiddenResponse as CapabilitiesAppsRetrieveForbiddenResponse,
        CapabilitiesAppsRetrieveForbiddenResponseData as CapabilitiesAppsRetrieveForbiddenResponseData,
    )
    from .capabilities_components_retrieve_bad_request_response import (
        CapabilitiesComponentsRetrieveBadRequestResponse as CapabilitiesComponentsRetrieveBadRequestResponse,
        CapabilitiesComponentsRetrieveBadRequestResponseData as CapabilitiesComponentsRetrieveBadRequestResponseData,
    )
    from .capabilities_components_retrieve_forbidden_response import (
        CapabilitiesComponentsRetrieveForbiddenResponse as CapabilitiesComponentsRetrieveForbiddenResponse,
        CapabilitiesComponentsRetrieveForbiddenResponseData as CapabilitiesComponentsRetrieveForbiddenResponseData,
    )
    from .capabilities_components_configuration_retrieve_bad_request_response import (
        CapabilitiesComponentsConfigurationRetrieveBadRequestResponse as CapabilitiesComponentsConfigurationRetrieveBadRequestResponse,
        CapabilitiesComponentsConfigurationRetrieveBadRequestResponseData as CapabilitiesComponentsConfigurationRetrieveBadRequestResponseData,
    )
    from .capabilities_components_configuration_retrieve_forbidden_response import (
        CapabilitiesComponentsConfigurationRetrieveForbiddenResponse as CapabilitiesComponentsConfigurationRetrieveForbiddenResponse,
        CapabilitiesComponentsConfigurationRetrieveForbiddenResponseData as CapabilitiesComponentsConfigurationRetrieveForbiddenResponseData,
    )
    from .capabilities_components_configuration_bundle_retrieve_bad_request_response import (
        CapabilitiesComponentsConfigurationBundleRetrieveBadRequestResponse as CapabilitiesComponentsConfigurationBundleRetrieveBadRequestResponse,
        CapabilitiesComponentsConfigurationBundleRetrieveBadRequestResponseData as CapabilitiesComponentsConfigurationBundleRetrieveBadRequestResponseData,
    )
    from .capabilities_components_configuration_bundle_retrieve_forbidden_response import (
        CapabilitiesComponentsConfigurationBundleRetrieveForbiddenResponse as CapabilitiesComponentsConfigurationBundleRetrieveForbiddenResponse,
        CapabilitiesComponentsConfigurationBundleRetrieveForbiddenResponseData as CapabilitiesComponentsConfigurationBundleRetrieveForbiddenResponseData,
    )
    from .capabilities_components_properties_options_retrieve_bad_request_response import (
        CapabilitiesComponentsPropertiesOptionsRetrieveBadRequestResponse as CapabilitiesComponentsPropertiesOptionsRetrieveBadRequestResponse,
        CapabilitiesComponentsPropertiesOptionsRetrieveBadRequestResponseData as CapabilitiesComponentsPropertiesOptionsRetrieveBadRequestResponseData,
    )
    from .capabilities_components_properties_options_retrieve_forbidden_response import (
        CapabilitiesComponentsPropertiesOptionsRetrieveForbiddenResponse as CapabilitiesComponentsPropertiesOptionsRetrieveForbiddenResponse,
        CapabilitiesComponentsPropertiesOptionsRetrieveForbiddenResponseData as CapabilitiesComponentsPropertiesOptionsRetrieveForbiddenResponseData,
    )
    from .capabilities_providers_retrieve_forbidden_response import (
        CapabilitiesProvidersRetrieveForbiddenResponse as CapabilitiesProvidersRetrieveForbiddenResponse,
        CapabilitiesProvidersRetrieveForbiddenResponseData as CapabilitiesProvidersRetrieveForbiddenResponseData,
    )
    from .communication_records_retrieve_bad_request_response import (
        CommunicationRecordsRetrieveBadRequestResponse as CommunicationRecordsRetrieveBadRequestResponse,
        CommunicationRecordsRetrieveBadRequestResponseData as CommunicationRecordsRetrieveBadRequestResponseData,
    )
    from .configured_capabilities_list_bad_request_response import (
        ConfiguredCapabilitiesListBadRequestResponse as ConfiguredCapabilitiesListBadRequestResponse,
        ConfiguredCapabilitiesListBadRequestResponseData as ConfiguredCapabilitiesListBadRequestResponseData,
    )
    from .configured_capabilities_list_forbidden_response import (
        ConfiguredCapabilitiesListForbiddenResponse as ConfiguredCapabilitiesListForbiddenResponse,
        ConfiguredCapabilitiesListForbiddenResponseData as ConfiguredCapabilitiesListForbiddenResponseData,
    )
    from .configured_capabilities_create_bad_request_response import (
        ConfiguredCapabilitiesCreateBadRequestResponse as ConfiguredCapabilitiesCreateBadRequestResponse,
        ConfiguredCapabilitiesCreateBadRequestResponseData as ConfiguredCapabilitiesCreateBadRequestResponseData,
    )
    from .configured_capabilities_create_forbidden_response import (
        ConfiguredCapabilitiesCreateForbiddenResponse as ConfiguredCapabilitiesCreateForbiddenResponse,
        ConfiguredCapabilitiesCreateForbiddenResponseData as ConfiguredCapabilitiesCreateForbiddenResponseData,
    )
    from .configured_capabilities_retrieve_bad_request_response import (
        ConfiguredCapabilitiesRetrieveBadRequestResponse as ConfiguredCapabilitiesRetrieveBadRequestResponse,
        ConfiguredCapabilitiesRetrieveBadRequestResponseData as ConfiguredCapabilitiesRetrieveBadRequestResponseData,
    )
    from .configured_capabilities_retrieve_forbidden_response import (
        ConfiguredCapabilitiesRetrieveForbiddenResponse as ConfiguredCapabilitiesRetrieveForbiddenResponse,
        ConfiguredCapabilitiesRetrieveForbiddenResponseData as ConfiguredCapabilitiesRetrieveForbiddenResponseData,
    )
    from .configured_capabilities_partial_update_bad_request_response import (
        ConfiguredCapabilitiesPartialUpdateBadRequestResponse as ConfiguredCapabilitiesPartialUpdateBadRequestResponse,
        ConfiguredCapabilitiesPartialUpdateBadRequestResponseData as ConfiguredCapabilitiesPartialUpdateBadRequestResponseData,
    )
    from .configured_capabilities_partial_update_forbidden_response import (
        ConfiguredCapabilitiesPartialUpdateForbiddenResponse as ConfiguredCapabilitiesPartialUpdateForbiddenResponse,
        ConfiguredCapabilitiesPartialUpdateForbiddenResponseData as ConfiguredCapabilitiesPartialUpdateForbiddenResponseData,
    )
    from .configured_capabilities_deploy_create_bad_request_response import (
        ConfiguredCapabilitiesDeployCreateBadRequestResponse as ConfiguredCapabilitiesDeployCreateBadRequestResponse,
        ConfiguredCapabilitiesDeployCreateBadRequestResponseData as ConfiguredCapabilitiesDeployCreateBadRequestResponseData,
    )
    from .configured_capabilities_deploy_create_forbidden_response import (
        ConfiguredCapabilitiesDeployCreateForbiddenResponse as ConfiguredCapabilitiesDeployCreateForbiddenResponse,
        ConfiguredCapabilitiesDeployCreateForbiddenResponseData as ConfiguredCapabilitiesDeployCreateForbiddenResponseData,
    )
    from .strategy_configured_capability_deployment_error import (
        StrategyConfiguredCapabilityDeploymentError as StrategyConfiguredCapabilityDeploymentError,
        StrategyConfiguredCapabilityDeploymentErrorData as StrategyConfiguredCapabilityDeploymentErrorData,
    )
    from .connections_list_bad_request_response import (
        ConnectionsListBadRequestResponse as ConnectionsListBadRequestResponse,
        ConnectionsListBadRequestResponseData as ConnectionsListBadRequestResponseData,
    )
    from .connections_list_forbidden_response import (
        ConnectionsListForbiddenResponse as ConnectionsListForbiddenResponse,
        ConnectionsListForbiddenResponseData as ConnectionsListForbiddenResponseData,
    )
    from .connections_create_bad_request_response import (
        ConnectionsCreateBadRequestResponse as ConnectionsCreateBadRequestResponse,
        ConnectionsCreateBadRequestResponseData as ConnectionsCreateBadRequestResponseData,
    )
    from .connections_create_forbidden_response import (
        ConnectionsCreateForbiddenResponse as ConnectionsCreateForbiddenResponse,
        ConnectionsCreateForbiddenResponseData as ConnectionsCreateForbiddenResponseData,
    )
    from .connections_retrieve_forbidden_response import (
        ConnectionsRetrieveForbiddenResponse as ConnectionsRetrieveForbiddenResponse,
        ConnectionsRetrieveForbiddenResponseData as ConnectionsRetrieveForbiddenResponseData,
    )
    from .connections_secret_update_bad_request_response import (
        ConnectionsSecretUpdateBadRequestResponse as ConnectionsSecretUpdateBadRequestResponse,
        ConnectionsSecretUpdateBadRequestResponseData as ConnectionsSecretUpdateBadRequestResponseData,
    )
    from .connections_secret_update_forbidden_response import (
        ConnectionsSecretUpdateForbiddenResponse as ConnectionsSecretUpdateForbiddenResponse,
        ConnectionsSecretUpdateForbiddenResponseData as ConnectionsSecretUpdateForbiddenResponseData,
    )
    from .connections_validate_create_bad_request_response import (
        ConnectionsValidateCreateBadRequestResponse as ConnectionsValidateCreateBadRequestResponse,
        ConnectionsValidateCreateBadRequestResponseData as ConnectionsValidateCreateBadRequestResponseData,
    )
    from .connections_validate_create_forbidden_response import (
        ConnectionsValidateCreateForbiddenResponse as ConnectionsValidateCreateForbiddenResponse,
        ConnectionsValidateCreateForbiddenResponseData as ConnectionsValidateCreateForbiddenResponseData,
    )
    from .pipedream_accounts_sync_create_bad_request_response import (
        PipedreamAccountsSyncCreateBadRequestResponse as PipedreamAccountsSyncCreateBadRequestResponse,
        PipedreamAccountsSyncCreateBadRequestResponseData as PipedreamAccountsSyncCreateBadRequestResponseData,
    )
    from .pipedream_accounts_sync_create_forbidden_response import (
        PipedreamAccountsSyncCreateForbiddenResponse as PipedreamAccountsSyncCreateForbiddenResponse,
        PipedreamAccountsSyncCreateForbiddenResponseData as PipedreamAccountsSyncCreateForbiddenResponseData,
    )
    from .pipedream_apps_catalog_retrieve_forbidden_response import (
        PipedreamAppsCatalogRetrieveForbiddenResponse as PipedreamAppsCatalogRetrieveForbiddenResponse,
        PipedreamAppsCatalogRetrieveForbiddenResponseData as PipedreamAppsCatalogRetrieveForbiddenResponseData,
    )
    from .pipedream_connect_sessions_retrieve_forbidden_response import (
        PipedreamConnectSessionsRetrieveForbiddenResponse as PipedreamConnectSessionsRetrieveForbiddenResponse,
        PipedreamConnectSessionsRetrieveForbiddenResponseData as PipedreamConnectSessionsRetrieveForbiddenResponseData,
    )
    from .pipedream_connect_token_create_bad_request_response import (
        PipedreamConnectTokenCreateBadRequestResponse as PipedreamConnectTokenCreateBadRequestResponse,
        PipedreamConnectTokenCreateBadRequestResponseData as PipedreamConnectTokenCreateBadRequestResponseData,
    )
    from .pipedream_connect_token_create_forbidden_response import (
        PipedreamConnectTokenCreateForbiddenResponse as PipedreamConnectTokenCreateForbiddenResponse,
        PipedreamConnectTokenCreateForbiddenResponseData as PipedreamConnectTokenCreateForbiddenResponseData,
    )
    from .recipes_create_bad_request_response import (
        RecipesCreateBadRequestResponse as RecipesCreateBadRequestResponse,
        RecipesCreateBadRequestResponseData as RecipesCreateBadRequestResponseData,
    )
    from .recipes_create_forbidden_response import (
        RecipesCreateForbiddenResponse as RecipesCreateForbiddenResponse,
        RecipesCreateForbiddenResponseData as RecipesCreateForbiddenResponseData,
    )
    from .recipes_prepare_create_bad_request_response import (
        RecipesPrepareCreateBadRequestResponse as RecipesPrepareCreateBadRequestResponse,
        RecipesPrepareCreateBadRequestResponseData as RecipesPrepareCreateBadRequestResponseData,
    )
    from .recipes_prepare_create_forbidden_response import (
        RecipesPrepareCreateForbiddenResponse as RecipesPrepareCreateForbiddenResponse,
        RecipesPrepareCreateForbiddenResponseData as RecipesPrepareCreateForbiddenResponseData,
    )
    from .recipes_slot_options_create_bad_request_response import (
        RecipesSlotOptionsCreateBadRequestResponse as RecipesSlotOptionsCreateBadRequestResponse,
        RecipesSlotOptionsCreateBadRequestResponseData as RecipesSlotOptionsCreateBadRequestResponseData,
    )
    from .recipes_slot_options_create_forbidden_response import (
        RecipesSlotOptionsCreateForbiddenResponse as RecipesSlotOptionsCreateForbiddenResponse,
        RecipesSlotOptionsCreateForbiddenResponseData as RecipesSlotOptionsCreateForbiddenResponseData,
    )
    from .run_groups_list_bad_request_response import (
        RunGroupsListBadRequestResponse as RunGroupsListBadRequestResponse,
        RunGroupsListBadRequestResponseData as RunGroupsListBadRequestResponseData,
    )
    from .run_groups_cancel_create_forbidden_response import (
        RunGroupsCancelCreateForbiddenResponse as RunGroupsCancelCreateForbiddenResponse,
        RunGroupsCancelCreateForbiddenResponseData as RunGroupsCancelCreateForbiddenResponseData,
    )
    from .run_groups_metadata_partial_update_bad_request_response import (
        RunGroupsMetadataPartialUpdateBadRequestResponse as RunGroupsMetadataPartialUpdateBadRequestResponse,
        RunGroupsMetadataPartialUpdateBadRequestResponseData as RunGroupsMetadataPartialUpdateBadRequestResponseData,
    )
    from .run_groups_metadata_partial_update_forbidden_response import (
        RunGroupsMetadataPartialUpdateForbiddenResponse as RunGroupsMetadataPartialUpdateForbiddenResponse,
        RunGroupsMetadataPartialUpdateForbiddenResponseData as RunGroupsMetadataPartialUpdateForbiddenResponseData,
    )
    from .run_groups_pause_create_forbidden_response import (
        RunGroupsPauseCreateForbiddenResponse as RunGroupsPauseCreateForbiddenResponse,
        RunGroupsPauseCreateForbiddenResponseData as RunGroupsPauseCreateForbiddenResponseData,
    )
    from .run_groups_resume_create_forbidden_response import (
        RunGroupsResumeCreateForbiddenResponse as RunGroupsResumeCreateForbiddenResponse,
        RunGroupsResumeCreateForbiddenResponseData as RunGroupsResumeCreateForbiddenResponseData,
    )
    from .runs_list_bad_request_response import (
        RunsListBadRequestResponse as RunsListBadRequestResponse,
        RunsListBadRequestResponseData as RunsListBadRequestResponseData,
    )
    from .runs_acknowledge_create_bad_request_response import (
        RunsAcknowledgeCreateBadRequestResponse as RunsAcknowledgeCreateBadRequestResponse,
        RunsAcknowledgeCreateBadRequestResponseData as RunsAcknowledgeCreateBadRequestResponseData,
    )
    from .runs_acknowledge_create_forbidden_response import (
        RunsAcknowledgeCreateForbiddenResponse as RunsAcknowledgeCreateForbiddenResponse,
        RunsAcknowledgeCreateForbiddenResponseData as RunsAcknowledgeCreateForbiddenResponseData,
    )
    from .runs_analysis_partial_update_bad_request_response import (
        RunsAnalysisPartialUpdateBadRequestResponse as RunsAnalysisPartialUpdateBadRequestResponse,
        RunsAnalysisPartialUpdateBadRequestResponseData as RunsAnalysisPartialUpdateBadRequestResponseData,
    )
    from .runs_analysis_partial_update_forbidden_response import (
        RunsAnalysisPartialUpdateForbiddenResponse as RunsAnalysisPartialUpdateForbiddenResponse,
        RunsAnalysisPartialUpdateForbiddenResponseData as RunsAnalysisPartialUpdateForbiddenResponseData,
    )
    from .runs_cancel_create_forbidden_response import (
        RunsCancelCreateForbiddenResponse as RunsCancelCreateForbiddenResponse,
        RunsCancelCreateForbiddenResponseData as RunsCancelCreateForbiddenResponseData,
    )
    from .runs_metadata_partial_update_bad_request_response import (
        RunsMetadataPartialUpdateBadRequestResponse as RunsMetadataPartialUpdateBadRequestResponse,
        RunsMetadataPartialUpdateBadRequestResponseData as RunsMetadataPartialUpdateBadRequestResponseData,
    )
    from .runs_metadata_partial_update_forbidden_response import (
        RunsMetadataPartialUpdateForbiddenResponse as RunsMetadataPartialUpdateForbiddenResponse,
        RunsMetadataPartialUpdateForbiddenResponseData as RunsMetadataPartialUpdateForbiddenResponseData,
    )
    from .runs_resume_review_create_bad_request_response import (
        RunsResumeReviewCreateBadRequestResponse as RunsResumeReviewCreateBadRequestResponse,
        RunsResumeReviewCreateBadRequestResponseData as RunsResumeReviewCreateBadRequestResponseData,
    )
    from .runs_resume_review_create_forbidden_response import (
        RunsResumeReviewCreateForbiddenResponse as RunsResumeReviewCreateForbiddenResponse,
        RunsResumeReviewCreateForbiddenResponseData as RunsResumeReviewCreateForbiddenResponseData,
    )
    from .json_value import JsonValue as JsonValue
    from .null_enum import NullEnum as NullEnum


# Names a model annotation can mention besides a model class. Pydantic re-evaluates an INHERITED
# annotation that needs a forward ref in the SUBCLASS's module, not the base's, so a fernMode
# `<Union>_<Variant>` subclass of a model declaring ``children: List[AstNodeInput]`` looks for
# ``List`` in the union's module -- which has no reason to import it. Supplying them through the
# rebuild namespace covers every such name at once. Module globals are layered on top, so a schema
# that happens to be named ``Field`` still wins.
_BUILTIN_NAMESPACE = {
    "typing": typing,
    "Annotated": typing.Annotated,
    "Any": typing.Any,
    "Dict": typing.Dict,
    "List": typing.List,
    "Literal": typing.Literal,
    "Optional": typing.Optional,
    "Union": typing.Union,
    "Field": pydantic.Field,
    "TypeAdapter": pydantic.TypeAdapter,
    "UniqueItems": _base_model.UniqueItems,
}

_MODEL_TO_MODULE = {
    "PublicActionExecution": "public_action_execution",
    "ActionsRerunCreateRequest": "actions_rerun_create_request",
    "StrategyActionExecutionResumeRequest": "strategy_action_execution_resume_request",
    "PublicActionSkipContext": "public_action_skip_context",
    "ActionSkipRequest": "action_skip_request",
    "PaginatedPublicAutomationSummaryList": "paginated_public_automation_summary_list",
    "AutomationsListRequestOrdering": "automations_list_request_ordering",
    "PublicAutomationCreateRequest": "public_automation_create_request",
    "PublicAutomationSummary": "public_automation_summary",
    "PublicAutomationDetail": "public_automation_detail",
    "PatchedPublicAutomationMetadataRequest": "patched_public_automation_metadata_request",
    "PublicAutomationMetadata": "public_automation_metadata",
    "StrategyActivationPreflight": "strategy_activation_preflight",
    "PublicBulkRunRequest": "public_bulk_run_request",
    "PublicBulkRunResult": "public_bulk_run_result",
    "PublicBulkRunPreview": "public_bulk_run_preview",
    "StrategyConfigurationState": "strategy_configuration_state",
    "StrategyConfigurationSaveRequest": "strategy_configuration_save_request",
    "ConfigurationDraftToken": "configuration_draft_token",
    "ConfigurationPreflight": "configuration_preflight",
    "ConfigurationPublicationRequest": "configuration_publication_request",
    "StrategyConfigurationVersion": "strategy_configuration_version",
    "StrategyActivationRequest": "strategy_activation_request",
    "PatchedRunMetadataPatch": "patched_run_metadata_patch",
    "RunMetadataPatch": "run_metadata_patch",
    "PublicAutomationRunRequest": "public_automation_run_request",
    "PublicAutomationRunReceipt": "public_automation_run_receipt",
    "DraftSetupOptions": "draft_setup_options",
    "PublicDraftSetupOption": "public_draft_setup_option",
    "StrategyValidationRequest": "strategy_validation_request",
    "StrategyValidationResponse": "strategy_validation_response",
    "StrategyCapabilityAppListProjection": "strategy_capability_app_list_projection",
    "StrategyCapabilityListProjection": "strategy_capability_list_projection",
    "CapabilitiesComponentsRetrieveRequestKind": "capabilities_components_retrieve_request_kind",
    "StrategyCapabilityPropertyListProjection": "strategy_capability_property_list_projection",
    "StrategyCapabilityConfigurationBundleProjection": "strategy_capability_configuration_bundle_projection",
    "StrategyCapabilityOptionListProjection": "strategy_capability_option_list_projection",
    "StrategyCapabilityProviderListProjection": "strategy_capability_provider_list_projection",
    "PublicCommunicationRecord": "public_communication_record",
    "PaginatedPublicConfiguredCapabilityList": "paginated_public_configured_capability_list",
    "ConfiguredCapabilitiesListRequestKind": "configured_capabilities_list_request_kind",
    "ConfiguredCapabilitiesListRequestOrdering": "configured_capabilities_list_request_ordering",
    "ConfiguredCapabilitiesListRequestStatus": "configured_capabilities_list_request_status",
    "PublicConfiguredCapabilityRequest": "public_configured_capability_request",
    "PublicConfiguredCapability": "public_configured_capability",
    "PublicConfiguredCapabilityDetail": "public_configured_capability_detail",
    "PatchedPublicConfiguredCapabilityRequest": "patched_public_configured_capability_request",
    "StrategyConfiguredCapabilityDeployRequest": "strategy_configured_capability_deploy_request",
    "PaginatedPublicConnectionList": "paginated_public_connection_list",
    "ConnectionsListRequestEnvironment": "connections_list_request_environment",
    "ConnectionsListRequestOrdering": "connections_list_request_ordering",
    "ConnectionsListRequestProvider": "connections_list_request_provider",
    "ConnectionsListRequestStatus": "connections_list_request_status",
    "PublicConnectionCreate": "public_connection_create",
    "PublicConnection": "public_connection",
    "PublicConnectionSecret": "public_connection_secret",
    "PublicOrganization": "public_organization",
    "PublicPipedreamAccountSync": "public_pipedream_account_sync",
    "PipedreamAppCatalog": "pipedream_app_catalog",
    "PipedreamConnectSessionStatus": "pipedream_connect_session_status",
    "PublicPipedreamConnectTokenRequest": "public_pipedream_connect_token_request",
    "PipedreamConnectTokenResult": "pipedream_connect_token_result",
    "StrategyRecipeList": "strategy_recipe_list",
    "StrategyRecipe": "strategy_recipe",
    "StrategyRecipeCopy": "strategy_recipe_copy",
    "StrategyRecipePrepare": "strategy_recipe_prepare",
    "RecipePrepared": "recipe_prepared",
    "RecipeSlotOptionsRequest": "recipe_slot_options_request",
    "RecipeSlotOption": "recipe_slot_option",
    "PaginatedPublicRunGroupList": "paginated_public_run_group_list",
    "RunGroupsListRequestOrdering": "run_groups_list_request_ordering",
    "RunGroupsListRequestStatus": "run_groups_list_request_status",
    "PublicRunGroup": "public_run_group",
    "PublicRunGroupAction": "public_run_group_action",
    "PaginatedPublicRunGroupRowList": "paginated_public_run_group_row_list",
    "PaginatedPublicAutomationRunList": "paginated_public_automation_run_list",
    "RunsListRequestOrdering": "runs_list_request_ordering",
    "RunsListRequestStatus": "runs_list_request_status",
    "PublicAutomationRun": "public_automation_run",
    "StrategyRunAcknowledge": "strategy_run_acknowledge",
    "PaginatedPublicActionExecutionList": "paginated_public_action_execution_list",
    "StrategyAnalysisReview": "strategy_analysis_review",
    "PatchedStrategyAnalysisCorrection": "patched_strategy_analysis_correction",
    "PaginatedPublicRunDispatchList": "paginated_public_run_dispatch_list",
    "StrategyRunResumeReview": "strategy_run_resume_review",
    "BadRequestErrorBody": "bad_request_error_body",
    "ForbiddenErrorBody": "forbidden_error_body",
    "ServiceUnavailableErrorBody": "service_unavailable_error_body",
    "PublicActionExecutionStatusEnum": "public_action_execution_status_enum",
    "PublicActionSkipControls": "public_action_skip_controls",
    "ActionReplacementField": "action_replacement_field",
    "ValueTypeEnum": "value_type_enum",
    "Status082Enum": "status082enum",
    "StrategyDraftConfigSchema": "strategy_draft_config_schema",
    "StrategyDraftConfigSchemaSchemaVersion": "strategy_draft_config_schema",
    "StrategyDraftConfigSchemaTrigger": "strategy_draft_config_schema",
    "StrategyDraftConfigSchemaObjective": "strategy_draft_config_schema",
    "StrategyDraftConfigSchemaTrigger_Manual": "strategy_draft_config_schema",
    "StrategyDraftConfigSchemaTrigger_ExternalEvent": "strategy_draft_config_schema",
    "StrategyDraftConfigSchemaObjective_Prompt": "strategy_draft_config_schema",
    "StrategyDraftConfigSchemaObjective_RetellAgent": "strategy_draft_config_schema",
    "StrategyDraftConfigSchemaObjective_NumberAgent": "strategy_draft_config_schema",
    "StrategyDraftConfigSchemaObjective_PerChannel": "strategy_draft_config_schema",
    "StrategyDraftSetupSchema": "strategy_draft_setup_schema",
    "RecipeSource": "recipe_source",
    "StrategyRunDisplaySchema": "strategy_run_display_schema",
    "StrategyRunDisplaySchemaContactNameFallback": "strategy_run_display_schema",
    "StrategyRunDisplaySchemaBadgesItem": "strategy_run_display_schema",
    "StrategyRunDisplaySchemaContactNameFallback_RunInput": "strategy_run_display_schema",
    "StrategyRunDisplaySchemaContactNameFallback_WorkflowDetailUrl": "strategy_run_display_schema",
    "StrategyRunDisplaySchemaContactNameFallback_WorkflowContext": "strategy_run_display_schema",
    "StrategyRunDisplaySchemaContactNameFallback_AnalysisParameter": "strategy_run_display_schema",
    "StrategyRunDisplaySchemaContactNameFallback_MergedAnalysisParameter": "strategy_run_display_schema",
    "StrategyRunDisplaySchemaContactNameFallback_ComputedParameter": "strategy_run_display_schema",
    "StrategyRunDisplaySchemaContactNameFallback_ActionResult": "strategy_run_display_schema",
    "StrategyRunDisplaySchemaContactNameFallback_RunMetadata": "strategy_run_display_schema",
    "StrategyRunDisplaySchemaBadgesItem_RunInput": "strategy_run_display_schema",
    "StrategyRunDisplaySchemaBadgesItem_WorkflowDetailUrl": "strategy_run_display_schema",
    "StrategyRunDisplaySchemaBadgesItem_WorkflowContext": "strategy_run_display_schema",
    "StrategyRunDisplaySchemaBadgesItem_AnalysisParameter": "strategy_run_display_schema",
    "StrategyRunDisplaySchemaBadgesItem_MergedAnalysisParameter": "strategy_run_display_schema",
    "StrategyRunDisplaySchemaBadgesItem_ComputedParameter": "strategy_run_display_schema",
    "StrategyRunDisplaySchemaBadgesItem_ActionResult": "strategy_run_display_schema",
    "StrategyRunDisplaySchemaBadgesItem_RunMetadata": "strategy_run_display_schema",
    "ComputedParameterDefinition": "computed_parameter_definition",
    "StrategySchedulingSchema": "strategy_scheduling_schema",
    "StrategyInputSchema": "strategy_input_schema",
    "StrategyInputSchemaContactField": "strategy_input_schema",
    "DraftInboundEntry": "draft_inbound_entry",
    "DraftInboundEntryPhoneNumberId": "draft_inbound_entry",
    "StrategyAnalysisFieldSettingsSchema": "strategy_analysis_field_settings_schema",
    "StrategyManagedAgentOverridesSchema": "strategy_managed_agent_overrides_schema",
    "DraftPursuit": "draft_pursuit",
    "DraftPursuitStepsItem": "draft_pursuit",
    "DraftPursuitStopConditionsItem": "draft_pursuit",
    "DraftPursuitStepsItem_Message": "draft_pursuit",
    "DraftPursuitStepsItem_Email": "draft_pursuit",
    "DraftPursuitStepsItem_Call": "draft_pursuit",
    "DraftPursuitStepsItem_Chat": "draft_pursuit",
    "DraftPursuitStopConditionsItem_CallAnswered": "draft_pursuit",
    "DraftPursuitStopConditionsItem_SmsReplyReceived": "draft_pursuit",
    "DraftPursuitStopConditionsItem_ReachedVoicemail": "draft_pursuit",
    "DraftPursuitStopConditionsItem_ChatEnded": "draft_pursuit",
    "DraftPursuitStopConditionsItem_UserResponded": "draft_pursuit",
    "DraftPursuitStopConditionsItem_IncomingChatReceived": "draft_pursuit",
    "DraftPursuitStopConditionsItem_IncomingCallReceived": "draft_pursuit",
    "DraftPursuitStopConditionsItem_AnalysisParameter": "draft_pursuit",
    "DraftPursuitStopConditionsItem_ExternalEvent": "draft_pursuit",
    "StrategyCancellationSchema": "strategy_cancellation_schema",
    "DraftCompletion": "draft_completion",
    "DraftCompletionConditionsItem": "draft_completion",
    "DraftCompletionConditionsItem_CallAnswered": "draft_completion",
    "DraftCompletionConditionsItem_ReachedVoicemail": "draft_completion",
    "DraftCompletionConditionsItem_ChatEnded": "draft_completion",
    "DraftCompletionConditionsItem_UserResponded": "draft_completion",
    "DraftCompletionConditionsItem_AnalysisParameter": "draft_completion",
    "DraftCompletionConditionsItem_ExternalEvent": "draft_completion",
    "DraftCompletionAction": "draft_completion_action",
    "DraftCompletionActionActionId": "draft_completion_action",
    "DraftCompletionActionSenderId": "draft_completion_action",
    "DraftCompletionActionTargetStrategyId": "draft_completion_action",
    "DraftCompletionActionInputMappingValue": "draft_completion_action",
    "DraftCompletionActionBindingsValue": "draft_completion_action",
    "DraftCompletionActionRunWhen": "draft_completion_action",
    "DraftCompletionActionInputMappingValue_Information": "draft_completion_action",
    "DraftCompletionActionInputMappingValue_RunInput": "draft_completion_action",
    "DraftCompletionActionInputMappingValue_WorkflowDetailUrl": "draft_completion_action",
    "DraftCompletionActionInputMappingValue_WorkflowContext": "draft_completion_action",
    "DraftCompletionActionInputMappingValue_Literal": "draft_completion_action",
    "DraftCompletionActionInputMappingValue_Template": "draft_completion_action",
    "DraftCompletionActionInputMappingValue_JsonTemplate": "draft_completion_action",
    "DraftCompletionActionInputMappingValue_AnalysisParameter": "draft_completion_action",
    "DraftCompletionActionInputMappingValue_MergedAnalysisParameter": "draft_completion_action",
    "DraftCompletionActionInputMappingValue_ComputedParameter": "draft_completion_action",
    "DraftCompletionActionInputMappingValue_ActionResult": "draft_completion_action",
    "DraftCompletionActionInputMappingValue_FirstAvailable": "draft_completion_action",
    "DraftCompletionActionInputMappingValue_List": "draft_completion_action",
    "DraftCompletionActionBindingsValue_RunInput": "draft_completion_action",
    "DraftCompletionActionBindingsValue_WorkflowDetailUrl": "draft_completion_action",
    "DraftCompletionActionBindingsValue_WorkflowContext": "draft_completion_action",
    "DraftCompletionActionBindingsValue_AnalysisParameter": "draft_completion_action",
    "DraftCompletionActionBindingsValue_MergedAnalysisParameter": "draft_completion_action",
    "DraftCompletionActionBindingsValue_ComputedParameter": "draft_completion_action",
    "DraftCompletionActionBindingsValue_ActionResult": "draft_completion_action",
    "DraftCompletionActionBindingsValue_FirstAvailable": "draft_completion_action",
    "DraftCompletionActionRunWhen_IsTruthy": "draft_completion_action",
    "DraftCompletionActionRunWhen_NotEquals": "draft_completion_action",
    "DraftCompletionActionStep": "draft_completion_action_step",
    "DraftCompletionActionStepActionId": "draft_completion_action_step",
    "DraftCompletionActionStepSenderId": "draft_completion_action_step",
    "DraftCompletionActionStepTargetStrategyId": "draft_completion_action_step",
    "DraftCompletionActionStepInputMappingValue": "draft_completion_action_step",
    "DraftCompletionActionStepBindingsValue": "draft_completion_action_step",
    "DraftCompletionActionStepRunWhen": "draft_completion_action_step",
    "DraftCompletionActionStepInputMappingValue_Information": "draft_completion_action_step",
    "DraftCompletionActionStepInputMappingValue_RunInput": "draft_completion_action_step",
    "DraftCompletionActionStepInputMappingValue_WorkflowDetailUrl": "draft_completion_action_step",
    "DraftCompletionActionStepInputMappingValue_WorkflowContext": "draft_completion_action_step",
    "DraftCompletionActionStepInputMappingValue_Literal": "draft_completion_action_step",
    "DraftCompletionActionStepInputMappingValue_Template": "draft_completion_action_step",
    "DraftCompletionActionStepInputMappingValue_JsonTemplate": "draft_completion_action_step",
    "DraftCompletionActionStepInputMappingValue_AnalysisParameter": "draft_completion_action_step",
    "DraftCompletionActionStepInputMappingValue_MergedAnalysisParameter": "draft_completion_action_step",
    "DraftCompletionActionStepInputMappingValue_ComputedParameter": "draft_completion_action_step",
    "DraftCompletionActionStepInputMappingValue_ActionResult": "draft_completion_action_step",
    "DraftCompletionActionStepInputMappingValue_FirstAvailable": "draft_completion_action_step",
    "DraftCompletionActionStepInputMappingValue_List": "draft_completion_action_step",
    "DraftCompletionActionStepBindingsValue_RunInput": "draft_completion_action_step",
    "DraftCompletionActionStepBindingsValue_WorkflowDetailUrl": "draft_completion_action_step",
    "DraftCompletionActionStepBindingsValue_WorkflowContext": "draft_completion_action_step",
    "DraftCompletionActionStepBindingsValue_AnalysisParameter": "draft_completion_action_step",
    "DraftCompletionActionStepBindingsValue_MergedAnalysisParameter": "draft_completion_action_step",
    "DraftCompletionActionStepBindingsValue_ComputedParameter": "draft_completion_action_step",
    "DraftCompletionActionStepBindingsValue_ActionResult": "draft_completion_action_step",
    "DraftCompletionActionStepBindingsValue_FirstAvailable": "draft_completion_action_step",
    "DraftCompletionActionStepRunWhen_IsTruthy": "draft_completion_action_step",
    "DraftCompletionActionStepRunWhen_NotEquals": "draft_completion_action_step",
    "StrategyRunInputActionValueSourceSchema": "strategy_run_input_action_value_source_schema",
    "StrategyRunInputActionValueSourceSchemaType": "strategy_run_input_action_value_source_schema",
    "StrategyWorkflowDetailUrlActionValueSourceSchema": "strategy_workflow_detail_url_action_value_source_schema",
    "StrategyWorkflowDetailUrlActionValueSourceSchemaType": "strategy_workflow_detail_url_action_value_source_schema",
    "StrategyWorkflowContextValueSourceSchema": "strategy_workflow_context_value_source_schema",
    "StrategyWorkflowContextValueSourceSchemaType": "strategy_workflow_context_value_source_schema",
    "StrategyAnalysisParameterActionValueSourceSchema": "strategy_analysis_parameter_action_value_source_schema",
    "StrategyAnalysisParameterActionValueSourceSchemaType": "strategy_analysis_parameter_action_value_source_schema",
    "StrategyMergedAnalysisParameterActionValueSourceSchema": "strategy_merged_analysis_parameter_action_value_source_schema",
    "StrategyMergedAnalysisParameterActionValueSourceSchemaType": "strategy_merged_analysis_parameter_action_value_source_schema",
    "StrategyComputedParameterActionValueSourceSchema": "strategy_computed_parameter_action_value_source_schema",
    "StrategyComputedParameterActionValueSourceSchemaType": "strategy_computed_parameter_action_value_source_schema",
    "StrategyActionResultValueSourceSchema": "strategy_action_result_value_source_schema",
    "StrategyActionResultValueSourceSchemaType": "strategy_action_result_value_source_schema",
    "StrategyRunMetadataSourceSchema": "strategy_run_metadata_source_schema",
    "StrategyRunMetadataSourceSchemaType": "strategy_run_metadata_source_schema",
    "FieldEnum": "field_enum",
    "ComputedParameterDefinitionTypeEnum": "computed_parameter_definition_type_enum",
    "StrategyInputTypeEnum": "strategy_input_type_enum",
    "StrategyManualTriggerSchema": "strategy_manual_trigger_schema",
    "StrategyManualTriggerSchemaType": "strategy_manual_trigger_schema",
    "DraftExternalEventTrigger": "draft_external_event_trigger",
    "DraftExternalEventTriggerType": "draft_external_event_trigger",
    "DraftExternalEventTriggerEventId": "draft_external_event_trigger",
    "DraftResourceReference": "draft_resource_reference",
    "DraftInboundEntryChannelEnum": "draft_inbound_entry_channel_enum",
    "StrategyInboundInputSchema": "strategy_inbound_input_schema",
    "StrategyInboundInputSchemaSourceEnum": "strategy_inbound_input_schema_source_enum",
    "StrategyPromptObjectiveSchema": "strategy_prompt_objective_schema",
    "StrategyPromptObjectiveSchemaType": "strategy_prompt_objective_schema",
    "StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem": "strategy_prompt_objective_schema",
    "StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem_String": "strategy_prompt_objective_schema",
    "StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem_Enum": "strategy_prompt_objective_schema",
    "StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem_Boolean": "strategy_prompt_objective_schema",
    "StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem_Number": "strategy_prompt_objective_schema",
    "DraftRetellObjective": "draft_retell_objective",
    "DraftRetellObjectiveType": "draft_retell_objective",
    "DraftRetellObjectiveConnectionId": "draft_retell_objective",
    "DraftRetellObjectiveAgentId": "draft_retell_objective",
    "DraftRetellObjectiveAgentVersion": "draft_retell_objective",
    "DraftRetellObjectiveAgentTag": "draft_retell_objective",
    "StrategyNumberAgentObjectiveSchema": "strategy_number_agent_objective_schema",
    "StrategyNumberAgentObjectiveSchemaType": "strategy_number_agent_objective_schema",
    "DraftPerChannelObjective": "draft_per_channel_objective",
    "DraftPerChannelObjectiveType": "draft_per_channel_objective",
    "DraftPerChannelObjectiveCall": "draft_per_channel_objective",
    "DraftPerChannelObjectiveChat": "draft_per_channel_objective",
    "DraftPerChannelObjectiveCall_Prompt": "draft_per_channel_objective",
    "DraftPerChannelObjectiveCall_RetellAgent": "draft_per_channel_objective",
    "DraftPerChannelObjectiveCall_NumberAgent": "draft_per_channel_objective",
    "DraftPerChannelObjectiveChat_Prompt": "draft_per_channel_objective",
    "DraftPerChannelObjectiveChat_RetellAgent": "draft_per_channel_objective",
    "DraftPerChannelObjectiveChat_NumberAgent": "draft_per_channel_objective",
    "StrategyStringPostCallAnalysisVariableSchema": "strategy_string_post_call_analysis_variable_schema",
    "StrategyStringPostCallAnalysisVariableSchemaType": "strategy_string_post_call_analysis_variable_schema",
    "StrategyEnumPostCallAnalysisVariableSchema": "strategy_enum_post_call_analysis_variable_schema",
    "StrategyEnumPostCallAnalysisVariableSchemaType": "strategy_enum_post_call_analysis_variable_schema",
    "StrategyBooleanPostCallAnalysisVariableSchema": "strategy_boolean_post_call_analysis_variable_schema",
    "StrategyBooleanPostCallAnalysisVariableSchemaType": "strategy_boolean_post_call_analysis_variable_schema",
    "StrategyNumberPostCallAnalysisVariableSchema": "strategy_number_post_call_analysis_variable_schema",
    "StrategyNumberPostCallAnalysisVariableSchemaType": "strategy_number_post_call_analysis_variable_schema",
    "StrategyAnalysisFieldSettingSchema": "strategy_analysis_field_setting_schema",
    "StrategyManagedAgentOverrideSchema": "strategy_managed_agent_override_schema",
    "StrategyBusinessHoursSchema": "strategy_business_hours_schema",
    "StrategyContactHoursSchema": "strategy_contact_hours_schema",
    "StrategyPursuitDestinationsSchema": "strategy_pursuit_destinations_schema",
    "DraftSenders": "draft_senders",
    "DraftSendersCallPhoneNumberId": "draft_senders",
    "DraftSendersMessagePhoneNumberId": "draft_senders",
    "DraftSendersMessageTransport": "draft_senders",
    "DraftSendersChatPhoneNumberId": "draft_senders",
    "DraftSendersEmailId": "draft_senders",
    "DraftSendersMessageTransport_Wattson": "draft_senders",
    "DraftSendersMessageTransport_Twilio": "draft_senders",
    "StrategyBusinessHoursDaySchema": "strategy_business_hours_day_schema",
    "StrategyWeekdayEnum": "strategy_weekday_enum",
    "StrategyBusinessHoursWindowSchema": "strategy_business_hours_window_schema",
    "StrategyWattsonMessageTransportSchema": "strategy_wattson_message_transport_schema",
    "StrategyWattsonMessageTransportSchemaProvider": "strategy_wattson_message_transport_schema",
    "DraftTwilioTransport": "draft_twilio_transport",
    "DraftTwilioTransportProvider": "draft_twilio_transport",
    "DraftTwilioTransportConnectionId": "draft_twilio_transport",
    "StrategyMessagePursuitStepSchema": "strategy_message_pursuit_step_schema",
    "StrategyMessagePursuitStepSchemaChannel": "strategy_message_pursuit_step_schema",
    "StrategyEmailPursuitStepSchema": "strategy_email_pursuit_step_schema",
    "StrategyEmailPursuitStepSchemaChannel": "strategy_email_pursuit_step_schema",
    "StrategyCallPursuitStepSchema": "strategy_call_pursuit_step_schema",
    "StrategyCallPursuitStepSchemaChannel": "strategy_call_pursuit_step_schema",
    "StrategyChatPursuitStepSchema": "strategy_chat_pursuit_step_schema",
    "StrategyChatPursuitStepSchemaChannel": "strategy_chat_pursuit_step_schema",
    "StrategyPursuitDelaySchema": "strategy_pursuit_delay_schema",
    "StrategyPursuitDelaySchemaName": "strategy_pursuit_delay_schema",
    "TimeUnitEnum": "time_unit_enum",
    "StrategyPromptFieldsSchema": "strategy_prompt_fields_schema",
    "StrategyCallAnsweredConditionSchema": "strategy_call_answered_condition_schema",
    "StrategyCallAnsweredConditionSchemaType": "strategy_call_answered_condition_schema",
    "StrategySmsReplyReceivedConditionSchema": "strategy_sms_reply_received_condition_schema",
    "StrategySmsReplyReceivedConditionSchemaType": "strategy_sms_reply_received_condition_schema",
    "StrategyReachedVoicemailConditionSchema": "strategy_reached_voicemail_condition_schema",
    "StrategyReachedVoicemailConditionSchemaType": "strategy_reached_voicemail_condition_schema",
    "StrategyChatEndedConditionSchema": "strategy_chat_ended_condition_schema",
    "StrategyChatEndedConditionSchemaType": "strategy_chat_ended_condition_schema",
    "StrategyUserRespondedConditionSchema": "strategy_user_responded_condition_schema",
    "StrategyUserRespondedConditionSchemaType": "strategy_user_responded_condition_schema",
    "StrategyIncomingChatReceivedConditionSchema": "strategy_incoming_chat_received_condition_schema",
    "StrategyIncomingChatReceivedConditionSchemaType": "strategy_incoming_chat_received_condition_schema",
    "StrategyIncomingCallReceivedConditionSchema": "strategy_incoming_call_received_condition_schema",
    "StrategyIncomingCallReceivedConditionSchemaType": "strategy_incoming_call_received_condition_schema",
    "StrategyAnalysisParameterConditionSchema": "strategy_analysis_parameter_condition_schema",
    "StrategyAnalysisParameterConditionSchemaType": "strategy_analysis_parameter_condition_schema",
    "DraftExternalEventCondition": "draft_external_event_condition",
    "DraftExternalEventConditionType": "draft_external_event_condition",
    "DraftExternalEventConditionEventId": "draft_external_event_condition",
    "StrategyAnalysisParameterConditionSchemaOperatorEnum": "strategy_analysis_parameter_condition_schema_operator_enum",
    "ComparisonModeEnum": "comparison_mode_enum",
    "StrategyExternalEventCorrelationSchema": "strategy_external_event_correlation_schema",
    "StrategyCancellationConditionSchema": "strategy_cancellation_condition_schema",
    "StrategyCancellationConditionSchemaTypeEnum": "strategy_cancellation_condition_schema_type_enum",
    "StrategyCancellationConditionSchemaModeEnum": "strategy_cancellation_condition_schema_mode_enum",
    "StrategyCompletionTimeoutSchema": "strategy_completion_timeout_schema",
    "StrategyCompletionTimeoutSchemaName": "strategy_completion_timeout_schema",
    "Type3f9Enum": "type3f9enum",
    "DraftHttpOptions": "draft_http_options",
    "DraftHttpOptionsConnectionId": "draft_http_options",
    "StrategyActionFollowUpSchema": "strategy_action_follow_up_schema",
    "StrategyActionDelaySchema": "strategy_action_delay_schema",
    "StrategyActionDelaySchemaName": "strategy_action_delay_schema",
    "StrategyActionRetryPolicySchema": "strategy_action_retry_policy_schema",
    "BodyFormatEnum": "body_format_enum",
    "StrategyInformationActionValueSourceSchema": "strategy_information_action_value_source_schema",
    "StrategyInformationActionValueSourceSchemaType": "strategy_information_action_value_source_schema",
    "StrategyLiteralActionValueSourceSchema": "strategy_literal_action_value_source_schema",
    "StrategyLiteralActionValueSourceSchemaType": "strategy_literal_action_value_source_schema",
    "StrategyTemplateActionValueSourceSchema": "strategy_template_action_value_source_schema",
    "StrategyTemplateActionValueSourceSchemaType": "strategy_template_action_value_source_schema",
    "StrategyTemplateActionValueSourceSchemaBindingsValue": "strategy_template_action_value_source_schema",
    "StrategyTemplateActionValueSourceSchemaBindingsValue_RunInput": "strategy_template_action_value_source_schema",
    "StrategyTemplateActionValueSourceSchemaBindingsValue_WorkflowDetailUrl": "strategy_template_action_value_source_schema",
    "StrategyTemplateActionValueSourceSchemaBindingsValue_WorkflowContext": "strategy_template_action_value_source_schema",
    "StrategyTemplateActionValueSourceSchemaBindingsValue_AnalysisParameter": "strategy_template_action_value_source_schema",
    "StrategyTemplateActionValueSourceSchemaBindingsValue_MergedAnalysisParameter": "strategy_template_action_value_source_schema",
    "StrategyTemplateActionValueSourceSchemaBindingsValue_ComputedParameter": "strategy_template_action_value_source_schema",
    "StrategyTemplateActionValueSourceSchemaBindingsValue_ActionResult": "strategy_template_action_value_source_schema",
    "StrategyTemplateActionValueSourceSchemaBindingsValue_FirstAvailable": "strategy_template_action_value_source_schema",
    "StrategyJsonTemplateActionValueSourceSchema": "strategy_json_template_action_value_source_schema",
    "StrategyJsonTemplateActionValueSourceSchemaType": "strategy_json_template_action_value_source_schema",
    "StrategyJsonTemplateActionValueSourceSchemaBindingsValue": "strategy_json_template_action_value_source_schema",
    "StrategyJsonTemplateActionValueSourceSchemaBindingsValue_RunInput": "strategy_json_template_action_value_source_schema",
    "StrategyJsonTemplateActionValueSourceSchemaBindingsValue_WorkflowDetailUrl": "strategy_json_template_action_value_source_schema",
    "StrategyJsonTemplateActionValueSourceSchemaBindingsValue_WorkflowContext": "strategy_json_template_action_value_source_schema",
    "StrategyJsonTemplateActionValueSourceSchemaBindingsValue_AnalysisParameter": "strategy_json_template_action_value_source_schema",
    "StrategyJsonTemplateActionValueSourceSchemaBindingsValue_MergedAnalysisParameter": "strategy_json_template_action_value_source_schema",
    "StrategyJsonTemplateActionValueSourceSchemaBindingsValue_ComputedParameter": "strategy_json_template_action_value_source_schema",
    "StrategyJsonTemplateActionValueSourceSchemaBindingsValue_ActionResult": "strategy_json_template_action_value_source_schema",
    "StrategyJsonTemplateActionValueSourceSchemaBindingsValue_FirstAvailable": "strategy_json_template_action_value_source_schema",
    "StrategyFirstAvailableActionValueSourceSchema": "strategy_first_available_action_value_source_schema",
    "StrategyFirstAvailableActionValueSourceSchemaType": "strategy_first_available_action_value_source_schema",
    "StrategyFirstAvailableActionValueSourceSchemaSourcesItem": "strategy_first_available_action_value_source_schema",
    "StrategyFirstAvailableActionValueSourceSchemaSourcesItem_Information": "strategy_first_available_action_value_source_schema",
    "StrategyFirstAvailableActionValueSourceSchemaSourcesItem_RunInput": "strategy_first_available_action_value_source_schema",
    "StrategyFirstAvailableActionValueSourceSchemaSourcesItem_WorkflowDetailUrl": "strategy_first_available_action_value_source_schema",
    "StrategyFirstAvailableActionValueSourceSchemaSourcesItem_WorkflowContext": "strategy_first_available_action_value_source_schema",
    "StrategyFirstAvailableActionValueSourceSchemaSourcesItem_Literal": "strategy_first_available_action_value_source_schema",
    "StrategyFirstAvailableActionValueSourceSchemaSourcesItem_Template": "strategy_first_available_action_value_source_schema",
    "StrategyFirstAvailableActionValueSourceSchemaSourcesItem_JsonTemplate": "strategy_first_available_action_value_source_schema",
    "StrategyFirstAvailableActionValueSourceSchemaSourcesItem_AnalysisParameter": "strategy_first_available_action_value_source_schema",
    "StrategyFirstAvailableActionValueSourceSchemaSourcesItem_MergedAnalysisParameter": "strategy_first_available_action_value_source_schema",
    "StrategyFirstAvailableActionValueSourceSchemaSourcesItem_ComputedParameter": "strategy_first_available_action_value_source_schema",
    "StrategyFirstAvailableActionValueSourceSchemaSourcesItem_ActionResult": "strategy_first_available_action_value_source_schema",
    "StrategyListActionValueSourceSchema": "strategy_list_action_value_source_schema",
    "StrategyListActionValueSourceSchemaType": "strategy_list_action_value_source_schema",
    "StrategyListActionValueSourceSchemaItemsItem": "strategy_list_action_value_source_schema",
    "StrategyListActionValueSourceSchemaItemsItem_Information": "strategy_list_action_value_source_schema",
    "StrategyListActionValueSourceSchemaItemsItem_RunInput": "strategy_list_action_value_source_schema",
    "StrategyListActionValueSourceSchemaItemsItem_WorkflowDetailUrl": "strategy_list_action_value_source_schema",
    "StrategyListActionValueSourceSchemaItemsItem_WorkflowContext": "strategy_list_action_value_source_schema",
    "StrategyListActionValueSourceSchemaItemsItem_Literal": "strategy_list_action_value_source_schema",
    "StrategyListActionValueSourceSchemaItemsItem_Template": "strategy_list_action_value_source_schema",
    "StrategyListActionValueSourceSchemaItemsItem_JsonTemplate": "strategy_list_action_value_source_schema",
    "StrategyListActionValueSourceSchemaItemsItem_AnalysisParameter": "strategy_list_action_value_source_schema",
    "StrategyListActionValueSourceSchemaItemsItem_MergedAnalysisParameter": "strategy_list_action_value_source_schema",
    "StrategyListActionValueSourceSchemaItemsItem_ComputedParameter": "strategy_list_action_value_source_schema",
    "StrategyListActionValueSourceSchemaItemsItem_ActionResult": "strategy_list_action_value_source_schema",
    "StrategyListActionValueSourceSchemaItemsItem_FirstAvailable": "strategy_list_action_value_source_schema",
    "StrategyFirstAvailableInformationBindingSchema": "strategy_first_available_information_binding_schema",
    "StrategyFirstAvailableInformationBindingSchemaType": "strategy_first_available_information_binding_schema",
    "StrategyFirstAvailableInformationBindingSchemaSourcesItem": "strategy_first_available_information_binding_schema",
    "StrategyFirstAvailableInformationBindingSchemaSourcesItem_RunInput": "strategy_first_available_information_binding_schema",
    "StrategyFirstAvailableInformationBindingSchemaSourcesItem_WorkflowDetailUrl": "strategy_first_available_information_binding_schema",
    "StrategyFirstAvailableInformationBindingSchemaSourcesItem_WorkflowContext": "strategy_first_available_information_binding_schema",
    "StrategyFirstAvailableInformationBindingSchemaSourcesItem_AnalysisParameter": "strategy_first_available_information_binding_schema",
    "StrategyFirstAvailableInformationBindingSchemaSourcesItem_MergedAnalysisParameter": "strategy_first_available_information_binding_schema",
    "StrategyFirstAvailableInformationBindingSchemaSourcesItem_ComputedParameter": "strategy_first_available_information_binding_schema",
    "StrategyFirstAvailableInformationBindingSchemaSourcesItem_ActionResult": "strategy_first_available_information_binding_schema",
    "StrategyActionTruthConditionSchema": "strategy_action_truth_condition_schema",
    "StrategyActionTruthConditionSchemaSource": "strategy_action_truth_condition_schema",
    "StrategyActionTruthConditionSchemaSource_Information": "strategy_action_truth_condition_schema",
    "StrategyActionTruthConditionSchemaSource_RunInput": "strategy_action_truth_condition_schema",
    "StrategyActionTruthConditionSchemaSource_WorkflowDetailUrl": "strategy_action_truth_condition_schema",
    "StrategyActionTruthConditionSchemaSource_WorkflowContext": "strategy_action_truth_condition_schema",
    "StrategyActionTruthConditionSchemaSource_Literal": "strategy_action_truth_condition_schema",
    "StrategyActionTruthConditionSchemaSource_Template": "strategy_action_truth_condition_schema",
    "StrategyActionTruthConditionSchemaSource_JsonTemplate": "strategy_action_truth_condition_schema",
    "StrategyActionTruthConditionSchemaSource_AnalysisParameter": "strategy_action_truth_condition_schema",
    "StrategyActionTruthConditionSchemaSource_MergedAnalysisParameter": "strategy_action_truth_condition_schema",
    "StrategyActionTruthConditionSchemaSource_ComputedParameter": "strategy_action_truth_condition_schema",
    "StrategyActionTruthConditionSchemaSource_ActionResult": "strategy_action_truth_condition_schema",
    "StrategyActionComparisonConditionSchema": "strategy_action_comparison_condition_schema",
    "StrategyActionComparisonConditionSchemaSource": "strategy_action_comparison_condition_schema",
    "StrategyActionComparisonConditionSchemaSource_Information": "strategy_action_comparison_condition_schema",
    "StrategyActionComparisonConditionSchemaSource_RunInput": "strategy_action_comparison_condition_schema",
    "StrategyActionComparisonConditionSchemaSource_WorkflowDetailUrl": "strategy_action_comparison_condition_schema",
    "StrategyActionComparisonConditionSchemaSource_WorkflowContext": "strategy_action_comparison_condition_schema",
    "StrategyActionComparisonConditionSchemaSource_Literal": "strategy_action_comparison_condition_schema",
    "StrategyActionComparisonConditionSchemaSource_Template": "strategy_action_comparison_condition_schema",
    "StrategyActionComparisonConditionSchemaSource_JsonTemplate": "strategy_action_comparison_condition_schema",
    "StrategyActionComparisonConditionSchemaSource_AnalysisParameter": "strategy_action_comparison_condition_schema",
    "StrategyActionComparisonConditionSchemaSource_MergedAnalysisParameter": "strategy_action_comparison_condition_schema",
    "StrategyActionComparisonConditionSchemaSource_ComputedParameter": "strategy_action_comparison_condition_schema",
    "StrategyActionComparisonConditionSchemaSource_ActionResult": "strategy_action_comparison_condition_schema",
    "StrategyActionTruthConditionSchemaOperatorEnum": "strategy_action_truth_condition_schema_operator_enum",
    "StrategyActionComparisonConditionSchemaOperatorEnum": "strategy_action_comparison_condition_schema_operator_enum",
    "DraftSetupResource": "draft_setup_resource",
    "DraftSetupResourceProvider": "draft_setup_resource",
    "DraftSetupResourceChannel": "draft_setup_resource",
    "DraftSetupResourceChoice": "draft_setup_resource",
    "DraftSetupResourceErrorCode": "draft_setup_resource",
    "DraftSetupResourceChoice_Existing": "draft_setup_resource",
    "DraftSetupResourceChoice_Create": "draft_setup_resource",
    "DraftSetupResourceChoice_Later": "draft_setup_resource",
    "RecipeInputField": "recipe_input_field",
    "ResolvedSetupReference": "resolved_setup_reference",
    "ResolvedSetupReferencePathItem": "resolved_setup_reference",
    "ResolvedSetupReferenceResourceId": "resolved_setup_reference",
    "KindD4cEnum": "kind_d4c_enum",
    "RecipeCapabilityDefinition": "recipe_capability_definition",
    "Provider345Enum": "provider345enum",
    "BlankEnum": "blank_enum",
    "Channel1f2Enum": "channel1f2enum",
    "RecipePropertyPolicy": "recipe_property_policy",
    "ModeFa9Enum": "mode_fa9enum",
    "ExistingResourceChoice": "existing_resource_choice",
    "ExistingResourceChoiceMode": "existing_resource_choice",
    "CreateResourceChoice": "create_resource_choice",
    "CreateResourceChoiceMode": "create_resource_choice",
    "LaterResourceChoice": "later_resource_choice",
    "LaterResourceChoiceMode": "later_resource_choice",
    "ErrorCodeEnum": "error_code_enum",
    "PublicAutomationInput": "public_automation_input",
    "PublicAutomationInputTypeEnum": "public_automation_input_type_enum",
    "StrategyActivationDependency": "strategy_activation_dependency",
    "StrategyValidationWarning": "strategy_validation_warning",
    "Kind0fbEnum": "kind0fb_enum",
    "BulkRunSpacing": "bulk_run_spacing",
    "BulkRunRow": "bulk_run_row",
    "BulkRunSpacingModeEnum": "bulk_run_spacing_mode_enum",
    "PublicBulkRunResultRow": "public_bulk_run_result_row",
    "PublicBulkRunPreviewRow": "public_bulk_run_preview_row",
    "ConfigurationPublicationStatus": "configuration_publication_status",
    "StrategyConfiguration": "strategy_configuration",
    "ConfigurationPublisher": "configuration_publisher",
    "ConfigurationPublicationStatusStatusEnum": "configuration_publication_status_status_enum",
    "ConfigurationBlocker": "configuration_blocker",
    "ConfigurationDependency": "configuration_dependency",
    "Status572Enum": "status572enum",
    "RecipeSlot": "recipe_slot",
    "RecipeSlotProvider": "recipe_slot",
    "RecipeSlotChannel": "recipe_slot",
    "IncomingAnalysisField": "incoming_analysis_field",
    "StrategyCapabilityAppProjection": "strategy_capability_app_projection",
    "StrategyCapabilityProjection": "strategy_capability_projection",
    "RequiredDispatchChannelsAnyOfEnum": "required_dispatch_channels_any_of_enum",
    "StrategyCapabilityPropertyProjection": "strategy_capability_property_projection",
    "SecretEnum": "secret_enum",
    "StrategyCapabilityPropertyBundleProjection": "strategy_capability_property_bundle_projection",
    "OptionsStatusEnum": "options_status_enum",
    "StrategyCapabilityOptionProjection": "strategy_capability_option_projection",
    "StrategyCapabilityProviderProjection": "strategy_capability_provider_projection",
    "CommunicationRecordStatusEnum": "communication_record_status_enum",
    "CommunicationChannelEnum": "communication_channel_enum",
    "DirectionEnum": "direction_enum",
    "CommunicationRecordContent": "communication_record_content",
    "ConversationProvider": "conversation_provider",
    "ConversationOutcomes": "conversation_outcomes",
    "CommunicationDelivery": "communication_delivery",
    "CommunicationAnalysisReference": "communication_analysis_reference",
    "TranscriptContent": "transcript_content",
    "MessageContent": "message_content",
    "EmailContent": "email_content",
    "TranscriptTurn": "transcript_turn",
    "RoleEnum": "role_enum",
    "ConversationProviderTypeEnum": "conversation_provider_type_enum",
    "EventEnum": "event_enum",
    "ConversationProviderStatusEnum": "conversation_provider_status_enum",
    "DisconnectionReasonEnum": "disconnection_reason_enum",
    "ConversationProviderAnalysis": "conversation_provider_analysis",
    "UserSentimentEnum": "user_sentiment_enum",
    "CommunicationDeliveryStatusEnum": "communication_delivery_status_enum",
    "PublicConfiguredCapabilityKindEnum": "public_configured_capability_kind_enum",
    "Status815Enum": "status815enum",
    "ConfiguredCapabilityInputProperty": "configured_capability_input_property",
    "ProviderEnum": "provider_enum",
    "EnvironmentEnum": "environment_enum",
    "PublicConnectionStatusEnum": "public_connection_status_enum",
    "PublicConnectionCreateProviderEnum": "public_connection_create_provider_enum",
    "NativeConnectionConfig": "native_connection_config",
    "NativeConnectionConfigModeEnum": "native_connection_config_mode_enum",
    "PlacementEnum": "placement_enum",
    "ApiConfigValidator": "api_config_validator",
    "AutotaskTaskNoteConfig": "autotask_task_note_config",
    "AutotaskCreateTicketConfig": "autotask_create_ticket_config",
    "AutotaskLoadAdditionalDataConfig": "autotask_load_additional_data_config",
    "AutotaskFallbackFieldMap": "autotask_fallback_field_map",
    "AutotaskPriorityRule": "autotask_priority_rule",
    "AccessKeyIdentity": "access_key_identity",
    "PublicDeployment": "public_deployment",
    "ScopeEnum": "scope_enum",
    "TremiEnvironmentNameEnum": "tremi_environment_name_enum",
    "PipedreamCatalogApp": "pipedream_catalog_app",
    "PipedreamCatalogCategory": "pipedream_catalog_category",
    "AuthTypeEnum": "auth_type_enum",
    "PipedreamConnectSessionStatusStatusEnum": "pipedream_connect_session_status_status_enum",
    "StrategyRecipeSchema": "strategy_recipe_schema",
    "FormatVersionEnum": "format_version_enum",
    "AudienceEnum": "audience_enum",
    "RecipeConnectionRequirement": "recipe_connection_requirement",
    "StrategyConnectionProviderEnum": "strategy_connection_provider_enum",
    "RecipeSetupChoices": "recipe_setup_choices",
    "RecipeSetupChoicesResourcesValue": "recipe_setup_choices",
    "RecipeSetupChoicesResourcesValue_Existing": "recipe_setup_choices",
    "RecipeSetupChoicesResourcesValue_Create": "recipe_setup_choices",
    "RecipeSetupChoicesResourcesValue_Later": "recipe_setup_choices",
    "RecipeSetupIssue": "recipe_setup_issue",
    "AcceptedStrategyVersionStateEnum": "accepted_strategy_version_state_enum",
    "CommunicationRunStatusEnum": "communication_run_status_enum",
    "PublicRunGroupRow": "public_run_group_row",
    "PursuitStatusEnum": "pursuit_status_enum",
    "StrategyRunAcknowledgmentState": "strategy_run_acknowledgment_state",
    "PublicRunReviewControls": "public_run_review_controls",
    "StrategyAnalysisResult": "strategy_analysis_result",
    "StrategyMergedAnalysisResult": "strategy_merged_analysis_result",
    "StrategyComputedResult": "strategy_computed_result",
    "StrategyAnalysisResultChannelEnum": "strategy_analysis_result_channel_enum",
    "DefinitionsStatusEnum": "definitions_status_enum",
    "StrategyAnalysisParameter": "strategy_analysis_parameter",
    "AnalysisDefinition": "analysis_definition",
    "AnalysisCorrectionHistory": "analysis_correction_history",
    "AnalysisDefinitionTypeEnum": "analysis_definition_type_enum",
    "AnalysisDefinitionSourceEnum": "analysis_definition_source_enum",
    "StrategyMergedAnalysisParameter": "strategy_merged_analysis_parameter",
    "MergedAnalysisSource": "merged_analysis_source",
    "StrategyComputedParameter": "strategy_computed_parameter",
    "StrategyAnalysisChange": "strategy_analysis_change",
    "StrategyAnalysisAddition": "strategy_analysis_addition",
    "StrategyMergedAnalysisAddition": "strategy_merged_analysis_addition",
    "Type394Enum": "type394enum",
    "PublicRunDispatch": "public_run_dispatch",
    "PublicRunDispatchStatusEnum": "public_run_dispatch_status_enum",
    "CommunicationAttempt": "communication_attempt",
    "ApiErrorDetail": "api_error_detail",
    "PublicApiSuspensionError": "public_api_suspension_error",
    "PublicApiSuspensionErrorCode": "public_api_suspension_error",
    "ActionsRerunCreateBadRequestResponse": "actions_rerun_create_bad_request_response",
    "ActionsRerunCreateBadRequestResponseDetail": "actions_rerun_create_bad_request_response",
    "ActionsRerunCreateForbiddenResponse": "actions_rerun_create_forbidden_response",
    "ActionsRerunCreateServiceUnavailableResponse": "actions_rerun_create_service_unavailable_response",
    "ActionsResumeCreateBadRequestResponse": "actions_resume_create_bad_request_response",
    "ActionsResumeCreateForbiddenResponse": "actions_resume_create_forbidden_response",
    "ActionReplacementError": "action_replacement_error",
    "ActionsSkipCreateForbiddenResponse": "actions_skip_create_forbidden_response",
    "AutomationsListBadRequestResponse": "automations_list_bad_request_response",
    "AutomationsListForbiddenResponse": "automations_list_forbidden_response",
    "AutomationsCreateBadRequestResponse": "automations_create_bad_request_response",
    "AutomationsCreateForbiddenResponse": "automations_create_forbidden_response",
    "AutomationsPartialUpdateBadRequestResponse": "automations_partial_update_bad_request_response",
    "AutomationsPartialUpdateForbiddenResponse": "automations_partial_update_forbidden_response",
    "AutomationsActivationPreflightRetrieveBadRequestResponse": "automations_activation_preflight_retrieve_bad_request_response",
    "AutomationsActivationPreflightRetrieveForbiddenResponse": "automations_activation_preflight_retrieve_forbidden_response",
    "AutomationsBulkRunsCreateBadRequestResponse": "automations_bulk_runs_create_bad_request_response",
    "AutomationsBulkRunsCreateForbiddenResponse": "automations_bulk_runs_create_forbidden_response",
    "AutomationsBulkRunsValidateCreateBadRequestResponse": "automations_bulk_runs_validate_create_bad_request_response",
    "AutomationsBulkRunsValidateCreateForbiddenResponse": "automations_bulk_runs_validate_create_forbidden_response",
    "AutomationsConfigurationRetrieveForbiddenResponse": "automations_configuration_retrieve_forbidden_response",
    "AutomationsConfigurationUpdateBadRequestResponse": "automations_configuration_update_bad_request_response",
    "AutomationsConfigurationUpdateForbiddenResponse": "automations_configuration_update_forbidden_response",
    "AutomationsConfigurationPreflightCreateBadRequestResponse": "automations_configuration_preflight_create_bad_request_response",
    "AutomationsConfigurationPreflightCreateForbiddenResponse": "automations_configuration_preflight_create_forbidden_response",
    "AutomationsConfigurationPublishCreateBadRequestResponse": "automations_configuration_publish_create_bad_request_response",
    "AutomationsConfigurationPublishCreateForbiddenResponse": "automations_configuration_publish_create_forbidden_response",
    "AutomationsConfigurationVersionsRetrieveForbiddenResponse": "automations_configuration_versions_retrieve_forbidden_response",
    "AutomationsDisableCreateBadRequestResponse": "automations_disable_create_bad_request_response",
    "AutomationsDisableCreateForbiddenResponse": "automations_disable_create_forbidden_response",
    "AutomationsEnableCreateBadRequestResponse": "automations_enable_create_bad_request_response",
    "AutomationsEnableCreateForbiddenResponse": "automations_enable_create_forbidden_response",
    "AutomationsMetadataPartialUpdateBadRequestResponse": "automations_metadata_partial_update_bad_request_response",
    "AutomationsMetadataPartialUpdateForbiddenResponse": "automations_metadata_partial_update_forbidden_response",
    "AutomationsRunsCreateBadRequestResponse": "automations_runs_create_bad_request_response",
    "AutomationsRunsCreateForbiddenResponse": "automations_runs_create_forbidden_response",
    "AutomationsSetupOptionsCreateBadRequestResponse": "automations_setup_options_create_bad_request_response",
    "AutomationsSetupOptionsCreateForbiddenResponse": "automations_setup_options_create_forbidden_response",
    "AutomationsValidateCreateBadRequestResponse": "automations_validate_create_bad_request_response",
    "AutomationsValidateCreateForbiddenResponse": "automations_validate_create_forbidden_response",
    "CapabilitiesAppsRetrieveBadRequestResponse": "capabilities_apps_retrieve_bad_request_response",
    "CapabilitiesAppsRetrieveForbiddenResponse": "capabilities_apps_retrieve_forbidden_response",
    "CapabilitiesComponentsRetrieveBadRequestResponse": "capabilities_components_retrieve_bad_request_response",
    "CapabilitiesComponentsRetrieveForbiddenResponse": "capabilities_components_retrieve_forbidden_response",
    "CapabilitiesComponentsConfigurationRetrieveBadRequestResponse": "capabilities_components_configuration_retrieve_bad_request_response",
    "CapabilitiesComponentsConfigurationRetrieveForbiddenResponse": "capabilities_components_configuration_retrieve_forbidden_response",
    "CapabilitiesComponentsConfigurationBundleRetrieveBadRequestResponse": "capabilities_components_configuration_bundle_retrieve_bad_request_response",
    "CapabilitiesComponentsConfigurationBundleRetrieveForbiddenResponse": "capabilities_components_configuration_bundle_retrieve_forbidden_response",
    "CapabilitiesComponentsPropertiesOptionsRetrieveBadRequestResponse": "capabilities_components_properties_options_retrieve_bad_request_response",
    "CapabilitiesComponentsPropertiesOptionsRetrieveForbiddenResponse": "capabilities_components_properties_options_retrieve_forbidden_response",
    "CapabilitiesProvidersRetrieveForbiddenResponse": "capabilities_providers_retrieve_forbidden_response",
    "CommunicationRecordsRetrieveBadRequestResponse": "communication_records_retrieve_bad_request_response",
    "ConfiguredCapabilitiesListBadRequestResponse": "configured_capabilities_list_bad_request_response",
    "ConfiguredCapabilitiesListForbiddenResponse": "configured_capabilities_list_forbidden_response",
    "ConfiguredCapabilitiesCreateBadRequestResponse": "configured_capabilities_create_bad_request_response",
    "ConfiguredCapabilitiesCreateForbiddenResponse": "configured_capabilities_create_forbidden_response",
    "ConfiguredCapabilitiesRetrieveBadRequestResponse": "configured_capabilities_retrieve_bad_request_response",
    "ConfiguredCapabilitiesRetrieveForbiddenResponse": "configured_capabilities_retrieve_forbidden_response",
    "ConfiguredCapabilitiesPartialUpdateBadRequestResponse": "configured_capabilities_partial_update_bad_request_response",
    "ConfiguredCapabilitiesPartialUpdateForbiddenResponse": "configured_capabilities_partial_update_forbidden_response",
    "ConfiguredCapabilitiesDeployCreateBadRequestResponse": "configured_capabilities_deploy_create_bad_request_response",
    "ConfiguredCapabilitiesDeployCreateForbiddenResponse": "configured_capabilities_deploy_create_forbidden_response",
    "StrategyConfiguredCapabilityDeploymentError": "strategy_configured_capability_deployment_error",
    "ConnectionsListBadRequestResponse": "connections_list_bad_request_response",
    "ConnectionsListForbiddenResponse": "connections_list_forbidden_response",
    "ConnectionsCreateBadRequestResponse": "connections_create_bad_request_response",
    "ConnectionsCreateForbiddenResponse": "connections_create_forbidden_response",
    "ConnectionsRetrieveForbiddenResponse": "connections_retrieve_forbidden_response",
    "ConnectionsSecretUpdateBadRequestResponse": "connections_secret_update_bad_request_response",
    "ConnectionsSecretUpdateForbiddenResponse": "connections_secret_update_forbidden_response",
    "ConnectionsValidateCreateBadRequestResponse": "connections_validate_create_bad_request_response",
    "ConnectionsValidateCreateForbiddenResponse": "connections_validate_create_forbidden_response",
    "PipedreamAccountsSyncCreateBadRequestResponse": "pipedream_accounts_sync_create_bad_request_response",
    "PipedreamAccountsSyncCreateForbiddenResponse": "pipedream_accounts_sync_create_forbidden_response",
    "PipedreamAppsCatalogRetrieveForbiddenResponse": "pipedream_apps_catalog_retrieve_forbidden_response",
    "PipedreamConnectSessionsRetrieveForbiddenResponse": "pipedream_connect_sessions_retrieve_forbidden_response",
    "PipedreamConnectTokenCreateBadRequestResponse": "pipedream_connect_token_create_bad_request_response",
    "PipedreamConnectTokenCreateForbiddenResponse": "pipedream_connect_token_create_forbidden_response",
    "RecipesCreateBadRequestResponse": "recipes_create_bad_request_response",
    "RecipesCreateForbiddenResponse": "recipes_create_forbidden_response",
    "RecipesPrepareCreateBadRequestResponse": "recipes_prepare_create_bad_request_response",
    "RecipesPrepareCreateForbiddenResponse": "recipes_prepare_create_forbidden_response",
    "RecipesSlotOptionsCreateBadRequestResponse": "recipes_slot_options_create_bad_request_response",
    "RecipesSlotOptionsCreateForbiddenResponse": "recipes_slot_options_create_forbidden_response",
    "RunGroupsListBadRequestResponse": "run_groups_list_bad_request_response",
    "RunGroupsCancelCreateForbiddenResponse": "run_groups_cancel_create_forbidden_response",
    "RunGroupsMetadataPartialUpdateBadRequestResponse": "run_groups_metadata_partial_update_bad_request_response",
    "RunGroupsMetadataPartialUpdateForbiddenResponse": "run_groups_metadata_partial_update_forbidden_response",
    "RunGroupsPauseCreateForbiddenResponse": "run_groups_pause_create_forbidden_response",
    "RunGroupsResumeCreateForbiddenResponse": "run_groups_resume_create_forbidden_response",
    "RunsListBadRequestResponse": "runs_list_bad_request_response",
    "RunsAcknowledgeCreateBadRequestResponse": "runs_acknowledge_create_bad_request_response",
    "RunsAcknowledgeCreateForbiddenResponse": "runs_acknowledge_create_forbidden_response",
    "RunsAnalysisPartialUpdateBadRequestResponse": "runs_analysis_partial_update_bad_request_response",
    "RunsAnalysisPartialUpdateForbiddenResponse": "runs_analysis_partial_update_forbidden_response",
    "RunsCancelCreateForbiddenResponse": "runs_cancel_create_forbidden_response",
    "RunsMetadataPartialUpdateBadRequestResponse": "runs_metadata_partial_update_bad_request_response",
    "RunsMetadataPartialUpdateForbiddenResponse": "runs_metadata_partial_update_forbidden_response",
    "RunsResumeReviewCreateBadRequestResponse": "runs_resume_review_create_bad_request_response",
    "RunsResumeReviewCreateForbiddenResponse": "runs_resume_review_create_forbidden_response",
    "JsonValue": "json_value",
    "NullEnum": "null_enum",
    "ApiErrorDetailData": "api_error_detail",
    "PublicApiSuspensionErrorData": "public_api_suspension_error",
    "ActionsRerunCreateBadRequestResponseData": "actions_rerun_create_bad_request_response",
    "ActionsRerunCreateForbiddenResponseData": "actions_rerun_create_forbidden_response",
    "ActionsRerunCreateServiceUnavailableResponseData": "actions_rerun_create_service_unavailable_response",
    "ActionsResumeCreateBadRequestResponseData": "actions_resume_create_bad_request_response",
    "ActionsResumeCreateForbiddenResponseData": "actions_resume_create_forbidden_response",
    "ActionReplacementErrorData": "action_replacement_error",
    "ActionsSkipCreateForbiddenResponseData": "actions_skip_create_forbidden_response",
    "AutomationsListBadRequestResponseData": "automations_list_bad_request_response",
    "AutomationsListForbiddenResponseData": "automations_list_forbidden_response",
    "AutomationsCreateBadRequestResponseData": "automations_create_bad_request_response",
    "AutomationsCreateForbiddenResponseData": "automations_create_forbidden_response",
    "AutomationsPartialUpdateBadRequestResponseData": "automations_partial_update_bad_request_response",
    "AutomationsPartialUpdateForbiddenResponseData": "automations_partial_update_forbidden_response",
    "AutomationsActivationPreflightRetrieveBadRequestResponseData": "automations_activation_preflight_retrieve_bad_request_response",
    "AutomationsActivationPreflightRetrieveForbiddenResponseData": "automations_activation_preflight_retrieve_forbidden_response",
    "AutomationsBulkRunsCreateBadRequestResponseData": "automations_bulk_runs_create_bad_request_response",
    "AutomationsBulkRunsCreateForbiddenResponseData": "automations_bulk_runs_create_forbidden_response",
    "AutomationsBulkRunsValidateCreateBadRequestResponseData": "automations_bulk_runs_validate_create_bad_request_response",
    "AutomationsBulkRunsValidateCreateForbiddenResponseData": "automations_bulk_runs_validate_create_forbidden_response",
    "AutomationsConfigurationRetrieveForbiddenResponseData": "automations_configuration_retrieve_forbidden_response",
    "AutomationsConfigurationUpdateBadRequestResponseData": "automations_configuration_update_bad_request_response",
    "AutomationsConfigurationUpdateForbiddenResponseData": "automations_configuration_update_forbidden_response",
    "AutomationsConfigurationPreflightCreateBadRequestResponseData": "automations_configuration_preflight_create_bad_request_response",
    "AutomationsConfigurationPreflightCreateForbiddenResponseData": "automations_configuration_preflight_create_forbidden_response",
    "AutomationsConfigurationPublishCreateBadRequestResponseData": "automations_configuration_publish_create_bad_request_response",
    "AutomationsConfigurationPublishCreateForbiddenResponseData": "automations_configuration_publish_create_forbidden_response",
    "AutomationsConfigurationVersionsRetrieveForbiddenResponseData": "automations_configuration_versions_retrieve_forbidden_response",
    "AutomationsDisableCreateBadRequestResponseData": "automations_disable_create_bad_request_response",
    "AutomationsDisableCreateForbiddenResponseData": "automations_disable_create_forbidden_response",
    "AutomationsEnableCreateBadRequestResponseData": "automations_enable_create_bad_request_response",
    "AutomationsEnableCreateForbiddenResponseData": "automations_enable_create_forbidden_response",
    "AutomationsMetadataPartialUpdateBadRequestResponseData": "automations_metadata_partial_update_bad_request_response",
    "AutomationsMetadataPartialUpdateForbiddenResponseData": "automations_metadata_partial_update_forbidden_response",
    "AutomationsRunsCreateBadRequestResponseData": "automations_runs_create_bad_request_response",
    "AutomationsRunsCreateForbiddenResponseData": "automations_runs_create_forbidden_response",
    "AutomationsSetupOptionsCreateBadRequestResponseData": "automations_setup_options_create_bad_request_response",
    "AutomationsSetupOptionsCreateForbiddenResponseData": "automations_setup_options_create_forbidden_response",
    "AutomationsValidateCreateBadRequestResponseData": "automations_validate_create_bad_request_response",
    "AutomationsValidateCreateForbiddenResponseData": "automations_validate_create_forbidden_response",
    "CapabilitiesAppsRetrieveBadRequestResponseData": "capabilities_apps_retrieve_bad_request_response",
    "CapabilitiesAppsRetrieveForbiddenResponseData": "capabilities_apps_retrieve_forbidden_response",
    "CapabilitiesComponentsRetrieveBadRequestResponseData": "capabilities_components_retrieve_bad_request_response",
    "CapabilitiesComponentsRetrieveForbiddenResponseData": "capabilities_components_retrieve_forbidden_response",
    "CapabilitiesComponentsConfigurationRetrieveBadRequestResponseData": "capabilities_components_configuration_retrieve_bad_request_response",
    "CapabilitiesComponentsConfigurationRetrieveForbiddenResponseData": "capabilities_components_configuration_retrieve_forbidden_response",
    "CapabilitiesComponentsConfigurationBundleRetrieveBadRequestResponseData": "capabilities_components_configuration_bundle_retrieve_bad_request_response",
    "CapabilitiesComponentsConfigurationBundleRetrieveForbiddenResponseData": "capabilities_components_configuration_bundle_retrieve_forbidden_response",
    "CapabilitiesComponentsPropertiesOptionsRetrieveBadRequestResponseData": "capabilities_components_properties_options_retrieve_bad_request_response",
    "CapabilitiesComponentsPropertiesOptionsRetrieveForbiddenResponseData": "capabilities_components_properties_options_retrieve_forbidden_response",
    "CapabilitiesProvidersRetrieveForbiddenResponseData": "capabilities_providers_retrieve_forbidden_response",
    "CommunicationRecordsRetrieveBadRequestResponseData": "communication_records_retrieve_bad_request_response",
    "ConfiguredCapabilitiesListBadRequestResponseData": "configured_capabilities_list_bad_request_response",
    "ConfiguredCapabilitiesListForbiddenResponseData": "configured_capabilities_list_forbidden_response",
    "ConfiguredCapabilitiesCreateBadRequestResponseData": "configured_capabilities_create_bad_request_response",
    "ConfiguredCapabilitiesCreateForbiddenResponseData": "configured_capabilities_create_forbidden_response",
    "ConfiguredCapabilitiesRetrieveBadRequestResponseData": "configured_capabilities_retrieve_bad_request_response",
    "ConfiguredCapabilitiesRetrieveForbiddenResponseData": "configured_capabilities_retrieve_forbidden_response",
    "ConfiguredCapabilitiesPartialUpdateBadRequestResponseData": "configured_capabilities_partial_update_bad_request_response",
    "ConfiguredCapabilitiesPartialUpdateForbiddenResponseData": "configured_capabilities_partial_update_forbidden_response",
    "ConfiguredCapabilitiesDeployCreateBadRequestResponseData": "configured_capabilities_deploy_create_bad_request_response",
    "ConfiguredCapabilitiesDeployCreateForbiddenResponseData": "configured_capabilities_deploy_create_forbidden_response",
    "StrategyConfiguredCapabilityDeploymentErrorData": "strategy_configured_capability_deployment_error",
    "ConnectionsListBadRequestResponseData": "connections_list_bad_request_response",
    "ConnectionsListForbiddenResponseData": "connections_list_forbidden_response",
    "ConnectionsCreateBadRequestResponseData": "connections_create_bad_request_response",
    "ConnectionsCreateForbiddenResponseData": "connections_create_forbidden_response",
    "ConnectionsRetrieveForbiddenResponseData": "connections_retrieve_forbidden_response",
    "ConnectionsSecretUpdateBadRequestResponseData": "connections_secret_update_bad_request_response",
    "ConnectionsSecretUpdateForbiddenResponseData": "connections_secret_update_forbidden_response",
    "ConnectionsValidateCreateBadRequestResponseData": "connections_validate_create_bad_request_response",
    "ConnectionsValidateCreateForbiddenResponseData": "connections_validate_create_forbidden_response",
    "PipedreamAccountsSyncCreateBadRequestResponseData": "pipedream_accounts_sync_create_bad_request_response",
    "PipedreamAccountsSyncCreateForbiddenResponseData": "pipedream_accounts_sync_create_forbidden_response",
    "PipedreamAppsCatalogRetrieveForbiddenResponseData": "pipedream_apps_catalog_retrieve_forbidden_response",
    "PipedreamConnectSessionsRetrieveForbiddenResponseData": "pipedream_connect_sessions_retrieve_forbidden_response",
    "PipedreamConnectTokenCreateBadRequestResponseData": "pipedream_connect_token_create_bad_request_response",
    "PipedreamConnectTokenCreateForbiddenResponseData": "pipedream_connect_token_create_forbidden_response",
    "RecipesCreateBadRequestResponseData": "recipes_create_bad_request_response",
    "RecipesCreateForbiddenResponseData": "recipes_create_forbidden_response",
    "RecipesPrepareCreateBadRequestResponseData": "recipes_prepare_create_bad_request_response",
    "RecipesPrepareCreateForbiddenResponseData": "recipes_prepare_create_forbidden_response",
    "RecipesSlotOptionsCreateBadRequestResponseData": "recipes_slot_options_create_bad_request_response",
    "RecipesSlotOptionsCreateForbiddenResponseData": "recipes_slot_options_create_forbidden_response",
    "RunGroupsListBadRequestResponseData": "run_groups_list_bad_request_response",
    "RunGroupsCancelCreateForbiddenResponseData": "run_groups_cancel_create_forbidden_response",
    "RunGroupsMetadataPartialUpdateBadRequestResponseData": "run_groups_metadata_partial_update_bad_request_response",
    "RunGroupsMetadataPartialUpdateForbiddenResponseData": "run_groups_metadata_partial_update_forbidden_response",
    "RunGroupsPauseCreateForbiddenResponseData": "run_groups_pause_create_forbidden_response",
    "RunGroupsResumeCreateForbiddenResponseData": "run_groups_resume_create_forbidden_response",
    "RunsListBadRequestResponseData": "runs_list_bad_request_response",
    "RunsAcknowledgeCreateBadRequestResponseData": "runs_acknowledge_create_bad_request_response",
    "RunsAcknowledgeCreateForbiddenResponseData": "runs_acknowledge_create_forbidden_response",
    "RunsAnalysisPartialUpdateBadRequestResponseData": "runs_analysis_partial_update_bad_request_response",
    "RunsAnalysisPartialUpdateForbiddenResponseData": "runs_analysis_partial_update_forbidden_response",
    "RunsCancelCreateForbiddenResponseData": "runs_cancel_create_forbidden_response",
    "RunsMetadataPartialUpdateBadRequestResponseData": "runs_metadata_partial_update_bad_request_response",
    "RunsMetadataPartialUpdateForbiddenResponseData": "runs_metadata_partial_update_forbidden_response",
    "RunsResumeReviewCreateBadRequestResponseData": "runs_resume_review_create_bad_request_response",
    "RunsResumeReviewCreateForbiddenResponseData": "runs_resume_review_create_forbidden_response",
}

_REBUILD_NAMES = frozenset(
    {
        "PublicActionExecution",
        "ActionsRerunCreateRequest",
        "StrategyActionExecutionResumeRequest",
        "PublicActionSkipContext",
        "ActionSkipRequest",
        "PaginatedPublicAutomationSummaryList",
        "PublicAutomationCreateRequest",
        "PublicAutomationSummary",
        "PublicAutomationDetail",
        "PatchedPublicAutomationMetadataRequest",
        "PublicAutomationMetadata",
        "StrategyActivationPreflight",
        "PublicBulkRunRequest",
        "PublicBulkRunResult",
        "PublicBulkRunPreview",
        "StrategyConfigurationState",
        "StrategyConfigurationSaveRequest",
        "ConfigurationDraftToken",
        "ConfigurationPreflight",
        "ConfigurationPublicationRequest",
        "StrategyConfigurationVersion",
        "StrategyActivationRequest",
        "PatchedRunMetadataPatch",
        "RunMetadataPatch",
        "PublicAutomationRunRequest",
        "PublicAutomationRunReceipt",
        "DraftSetupOptions",
        "PublicDraftSetupOption",
        "StrategyValidationRequest",
        "StrategyValidationResponse",
        "StrategyCapabilityAppListProjection",
        "StrategyCapabilityListProjection",
        "StrategyCapabilityPropertyListProjection",
        "StrategyCapabilityConfigurationBundleProjection",
        "StrategyCapabilityOptionListProjection",
        "StrategyCapabilityProviderListProjection",
        "PublicCommunicationRecord",
        "PaginatedPublicConfiguredCapabilityList",
        "PublicConfiguredCapabilityRequest",
        "PublicConfiguredCapability",
        "PublicConfiguredCapabilityDetail",
        "PatchedPublicConfiguredCapabilityRequest",
        "StrategyConfiguredCapabilityDeployRequest",
        "PaginatedPublicConnectionList",
        "PublicConnectionCreate",
        "PublicConnection",
        "PublicConnectionSecret",
        "PublicOrganization",
        "PublicPipedreamAccountSync",
        "PipedreamAppCatalog",
        "PipedreamConnectSessionStatus",
        "PublicPipedreamConnectTokenRequest",
        "PipedreamConnectTokenResult",
        "StrategyRecipeList",
        "StrategyRecipe",
        "StrategyRecipeCopy",
        "StrategyRecipePrepare",
        "RecipePrepared",
        "RecipeSlotOptionsRequest",
        "RecipeSlotOption",
        "PaginatedPublicRunGroupList",
        "PublicRunGroup",
        "PublicRunGroupAction",
        "PaginatedPublicRunGroupRowList",
        "PaginatedPublicAutomationRunList",
        "PublicAutomationRun",
        "StrategyRunAcknowledge",
        "PaginatedPublicActionExecutionList",
        "StrategyAnalysisReview",
        "PatchedStrategyAnalysisCorrection",
        "PaginatedPublicRunDispatchList",
        "StrategyRunResumeReview",
        "ServiceUnavailableErrorBody",
        "PublicActionSkipControls",
        "ActionReplacementField",
        "StrategyDraftConfigSchema",
        "StrategyDraftConfigSchemaTrigger_Manual",
        "StrategyDraftConfigSchemaTrigger_ExternalEvent",
        "StrategyDraftConfigSchemaObjective_Prompt",
        "StrategyDraftConfigSchemaObjective_RetellAgent",
        "StrategyDraftConfigSchemaObjective_NumberAgent",
        "StrategyDraftConfigSchemaObjective_PerChannel",
        "StrategyDraftSetupSchema",
        "RecipeSource",
        "StrategyRunDisplaySchema",
        "StrategyRunDisplaySchemaContactNameFallback_RunInput",
        "StrategyRunDisplaySchemaContactNameFallback_WorkflowDetailUrl",
        "StrategyRunDisplaySchemaContactNameFallback_WorkflowContext",
        "StrategyRunDisplaySchemaContactNameFallback_AnalysisParameter",
        "StrategyRunDisplaySchemaContactNameFallback_MergedAnalysisParameter",
        "StrategyRunDisplaySchemaContactNameFallback_ComputedParameter",
        "StrategyRunDisplaySchemaContactNameFallback_ActionResult",
        "StrategyRunDisplaySchemaContactNameFallback_RunMetadata",
        "StrategyRunDisplaySchemaBadgesItem_RunInput",
        "StrategyRunDisplaySchemaBadgesItem_WorkflowDetailUrl",
        "StrategyRunDisplaySchemaBadgesItem_WorkflowContext",
        "StrategyRunDisplaySchemaBadgesItem_AnalysisParameter",
        "StrategyRunDisplaySchemaBadgesItem_MergedAnalysisParameter",
        "StrategyRunDisplaySchemaBadgesItem_ComputedParameter",
        "StrategyRunDisplaySchemaBadgesItem_ActionResult",
        "StrategyRunDisplaySchemaBadgesItem_RunMetadata",
        "ComputedParameterDefinition",
        "StrategySchedulingSchema",
        "StrategyInputSchema",
        "DraftInboundEntry",
        "StrategyAnalysisFieldSettingsSchema",
        "StrategyManagedAgentOverridesSchema",
        "DraftPursuit",
        "DraftPursuitStepsItem_Message",
        "DraftPursuitStepsItem_Email",
        "DraftPursuitStepsItem_Call",
        "DraftPursuitStepsItem_Chat",
        "DraftPursuitStopConditionsItem_CallAnswered",
        "DraftPursuitStopConditionsItem_SmsReplyReceived",
        "DraftPursuitStopConditionsItem_ReachedVoicemail",
        "DraftPursuitStopConditionsItem_ChatEnded",
        "DraftPursuitStopConditionsItem_UserResponded",
        "DraftPursuitStopConditionsItem_IncomingChatReceived",
        "DraftPursuitStopConditionsItem_IncomingCallReceived",
        "DraftPursuitStopConditionsItem_AnalysisParameter",
        "DraftPursuitStopConditionsItem_ExternalEvent",
        "StrategyCancellationSchema",
        "DraftCompletion",
        "DraftCompletionConditionsItem_CallAnswered",
        "DraftCompletionConditionsItem_ReachedVoicemail",
        "DraftCompletionConditionsItem_ChatEnded",
        "DraftCompletionConditionsItem_UserResponded",
        "DraftCompletionConditionsItem_AnalysisParameter",
        "DraftCompletionConditionsItem_ExternalEvent",
        "DraftCompletionAction",
        "DraftCompletionActionInputMappingValue_Information",
        "DraftCompletionActionInputMappingValue_RunInput",
        "DraftCompletionActionInputMappingValue_WorkflowDetailUrl",
        "DraftCompletionActionInputMappingValue_WorkflowContext",
        "DraftCompletionActionInputMappingValue_Literal",
        "DraftCompletionActionInputMappingValue_Template",
        "DraftCompletionActionInputMappingValue_JsonTemplate",
        "DraftCompletionActionInputMappingValue_AnalysisParameter",
        "DraftCompletionActionInputMappingValue_MergedAnalysisParameter",
        "DraftCompletionActionInputMappingValue_ComputedParameter",
        "DraftCompletionActionInputMappingValue_ActionResult",
        "DraftCompletionActionInputMappingValue_FirstAvailable",
        "DraftCompletionActionInputMappingValue_List",
        "DraftCompletionActionBindingsValue_RunInput",
        "DraftCompletionActionBindingsValue_WorkflowDetailUrl",
        "DraftCompletionActionBindingsValue_WorkflowContext",
        "DraftCompletionActionBindingsValue_AnalysisParameter",
        "DraftCompletionActionBindingsValue_MergedAnalysisParameter",
        "DraftCompletionActionBindingsValue_ComputedParameter",
        "DraftCompletionActionBindingsValue_ActionResult",
        "DraftCompletionActionBindingsValue_FirstAvailable",
        "DraftCompletionActionRunWhen_IsTruthy",
        "DraftCompletionActionRunWhen_NotEquals",
        "DraftCompletionActionStep",
        "DraftCompletionActionStepInputMappingValue_Information",
        "DraftCompletionActionStepInputMappingValue_RunInput",
        "DraftCompletionActionStepInputMappingValue_WorkflowDetailUrl",
        "DraftCompletionActionStepInputMappingValue_WorkflowContext",
        "DraftCompletionActionStepInputMappingValue_Literal",
        "DraftCompletionActionStepInputMappingValue_Template",
        "DraftCompletionActionStepInputMappingValue_JsonTemplate",
        "DraftCompletionActionStepInputMappingValue_AnalysisParameter",
        "DraftCompletionActionStepInputMappingValue_MergedAnalysisParameter",
        "DraftCompletionActionStepInputMappingValue_ComputedParameter",
        "DraftCompletionActionStepInputMappingValue_ActionResult",
        "DraftCompletionActionStepInputMappingValue_FirstAvailable",
        "DraftCompletionActionStepInputMappingValue_List",
        "DraftCompletionActionStepBindingsValue_RunInput",
        "DraftCompletionActionStepBindingsValue_WorkflowDetailUrl",
        "DraftCompletionActionStepBindingsValue_WorkflowContext",
        "DraftCompletionActionStepBindingsValue_AnalysisParameter",
        "DraftCompletionActionStepBindingsValue_MergedAnalysisParameter",
        "DraftCompletionActionStepBindingsValue_ComputedParameter",
        "DraftCompletionActionStepBindingsValue_ActionResult",
        "DraftCompletionActionStepBindingsValue_FirstAvailable",
        "DraftCompletionActionStepRunWhen_IsTruthy",
        "DraftCompletionActionStepRunWhen_NotEquals",
        "StrategyRunInputActionValueSourceSchema",
        "StrategyWorkflowDetailUrlActionValueSourceSchema",
        "StrategyWorkflowContextValueSourceSchema",
        "StrategyAnalysisParameterActionValueSourceSchema",
        "StrategyMergedAnalysisParameterActionValueSourceSchema",
        "StrategyComputedParameterActionValueSourceSchema",
        "StrategyActionResultValueSourceSchema",
        "StrategyRunMetadataSourceSchema",
        "StrategyManualTriggerSchema",
        "DraftExternalEventTrigger",
        "DraftResourceReference",
        "StrategyInboundInputSchema",
        "StrategyPromptObjectiveSchema",
        "StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem_String",
        "StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem_Enum",
        "StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem_Boolean",
        "StrategyPromptObjectiveSchemaPostCallAnalysisVariablesItem_Number",
        "DraftRetellObjective",
        "StrategyNumberAgentObjectiveSchema",
        "DraftPerChannelObjective",
        "DraftPerChannelObjectiveCall_Prompt",
        "DraftPerChannelObjectiveCall_RetellAgent",
        "DraftPerChannelObjectiveCall_NumberAgent",
        "DraftPerChannelObjectiveChat_Prompt",
        "DraftPerChannelObjectiveChat_RetellAgent",
        "DraftPerChannelObjectiveChat_NumberAgent",
        "StrategyStringPostCallAnalysisVariableSchema",
        "StrategyEnumPostCallAnalysisVariableSchema",
        "StrategyBooleanPostCallAnalysisVariableSchema",
        "StrategyNumberPostCallAnalysisVariableSchema",
        "StrategyAnalysisFieldSettingSchema",
        "StrategyManagedAgentOverrideSchema",
        "StrategyBusinessHoursSchema",
        "StrategyContactHoursSchema",
        "StrategyPursuitDestinationsSchema",
        "DraftSenders",
        "DraftSendersMessageTransport_Wattson",
        "DraftSendersMessageTransport_Twilio",
        "StrategyBusinessHoursDaySchema",
        "StrategyBusinessHoursWindowSchema",
        "StrategyWattsonMessageTransportSchema",
        "DraftTwilioTransport",
        "StrategyMessagePursuitStepSchema",
        "StrategyEmailPursuitStepSchema",
        "StrategyCallPursuitStepSchema",
        "StrategyChatPursuitStepSchema",
        "StrategyPursuitDelaySchema",
        "StrategyPromptFieldsSchema",
        "StrategyCallAnsweredConditionSchema",
        "StrategySmsReplyReceivedConditionSchema",
        "StrategyReachedVoicemailConditionSchema",
        "StrategyChatEndedConditionSchema",
        "StrategyUserRespondedConditionSchema",
        "StrategyIncomingChatReceivedConditionSchema",
        "StrategyIncomingCallReceivedConditionSchema",
        "StrategyAnalysisParameterConditionSchema",
        "DraftExternalEventCondition",
        "StrategyExternalEventCorrelationSchema",
        "StrategyCancellationConditionSchema",
        "StrategyCompletionTimeoutSchema",
        "DraftHttpOptions",
        "StrategyActionFollowUpSchema",
        "StrategyActionDelaySchema",
        "StrategyActionRetryPolicySchema",
        "StrategyInformationActionValueSourceSchema",
        "StrategyLiteralActionValueSourceSchema",
        "StrategyTemplateActionValueSourceSchema",
        "StrategyTemplateActionValueSourceSchemaBindingsValue_RunInput",
        "StrategyTemplateActionValueSourceSchemaBindingsValue_WorkflowDetailUrl",
        "StrategyTemplateActionValueSourceSchemaBindingsValue_WorkflowContext",
        "StrategyTemplateActionValueSourceSchemaBindingsValue_AnalysisParameter",
        "StrategyTemplateActionValueSourceSchemaBindingsValue_MergedAnalysisParameter",
        "StrategyTemplateActionValueSourceSchemaBindingsValue_ComputedParameter",
        "StrategyTemplateActionValueSourceSchemaBindingsValue_ActionResult",
        "StrategyTemplateActionValueSourceSchemaBindingsValue_FirstAvailable",
        "StrategyJsonTemplateActionValueSourceSchema",
        "StrategyJsonTemplateActionValueSourceSchemaBindingsValue_RunInput",
        "StrategyJsonTemplateActionValueSourceSchemaBindingsValue_WorkflowDetailUrl",
        "StrategyJsonTemplateActionValueSourceSchemaBindingsValue_WorkflowContext",
        "StrategyJsonTemplateActionValueSourceSchemaBindingsValue_AnalysisParameter",
        "StrategyJsonTemplateActionValueSourceSchemaBindingsValue_MergedAnalysisParameter",
        "StrategyJsonTemplateActionValueSourceSchemaBindingsValue_ComputedParameter",
        "StrategyJsonTemplateActionValueSourceSchemaBindingsValue_ActionResult",
        "StrategyJsonTemplateActionValueSourceSchemaBindingsValue_FirstAvailable",
        "StrategyFirstAvailableActionValueSourceSchema",
        "StrategyFirstAvailableActionValueSourceSchemaSourcesItem_Information",
        "StrategyFirstAvailableActionValueSourceSchemaSourcesItem_RunInput",
        "StrategyFirstAvailableActionValueSourceSchemaSourcesItem_WorkflowDetailUrl",
        "StrategyFirstAvailableActionValueSourceSchemaSourcesItem_WorkflowContext",
        "StrategyFirstAvailableActionValueSourceSchemaSourcesItem_Literal",
        "StrategyFirstAvailableActionValueSourceSchemaSourcesItem_Template",
        "StrategyFirstAvailableActionValueSourceSchemaSourcesItem_JsonTemplate",
        "StrategyFirstAvailableActionValueSourceSchemaSourcesItem_AnalysisParameter",
        "StrategyFirstAvailableActionValueSourceSchemaSourcesItem_MergedAnalysisParameter",
        "StrategyFirstAvailableActionValueSourceSchemaSourcesItem_ComputedParameter",
        "StrategyFirstAvailableActionValueSourceSchemaSourcesItem_ActionResult",
        "StrategyListActionValueSourceSchema",
        "StrategyListActionValueSourceSchemaItemsItem_Information",
        "StrategyListActionValueSourceSchemaItemsItem_RunInput",
        "StrategyListActionValueSourceSchemaItemsItem_WorkflowDetailUrl",
        "StrategyListActionValueSourceSchemaItemsItem_WorkflowContext",
        "StrategyListActionValueSourceSchemaItemsItem_Literal",
        "StrategyListActionValueSourceSchemaItemsItem_Template",
        "StrategyListActionValueSourceSchemaItemsItem_JsonTemplate",
        "StrategyListActionValueSourceSchemaItemsItem_AnalysisParameter",
        "StrategyListActionValueSourceSchemaItemsItem_MergedAnalysisParameter",
        "StrategyListActionValueSourceSchemaItemsItem_ComputedParameter",
        "StrategyListActionValueSourceSchemaItemsItem_ActionResult",
        "StrategyListActionValueSourceSchemaItemsItem_FirstAvailable",
        "StrategyFirstAvailableInformationBindingSchema",
        "StrategyFirstAvailableInformationBindingSchemaSourcesItem_RunInput",
        "StrategyFirstAvailableInformationBindingSchemaSourcesItem_WorkflowDetailUrl",
        "StrategyFirstAvailableInformationBindingSchemaSourcesItem_WorkflowContext",
        "StrategyFirstAvailableInformationBindingSchemaSourcesItem_AnalysisParameter",
        "StrategyFirstAvailableInformationBindingSchemaSourcesItem_MergedAnalysisParameter",
        "StrategyFirstAvailableInformationBindingSchemaSourcesItem_ComputedParameter",
        "StrategyFirstAvailableInformationBindingSchemaSourcesItem_ActionResult",
        "StrategyActionTruthConditionSchema",
        "StrategyActionTruthConditionSchemaSource_Information",
        "StrategyActionTruthConditionSchemaSource_RunInput",
        "StrategyActionTruthConditionSchemaSource_WorkflowDetailUrl",
        "StrategyActionTruthConditionSchemaSource_WorkflowContext",
        "StrategyActionTruthConditionSchemaSource_Literal",
        "StrategyActionTruthConditionSchemaSource_Template",
        "StrategyActionTruthConditionSchemaSource_JsonTemplate",
        "StrategyActionTruthConditionSchemaSource_AnalysisParameter",
        "StrategyActionTruthConditionSchemaSource_MergedAnalysisParameter",
        "StrategyActionTruthConditionSchemaSource_ComputedParameter",
        "StrategyActionTruthConditionSchemaSource_ActionResult",
        "StrategyActionComparisonConditionSchema",
        "StrategyActionComparisonConditionSchemaSource_Information",
        "StrategyActionComparisonConditionSchemaSource_RunInput",
        "StrategyActionComparisonConditionSchemaSource_WorkflowDetailUrl",
        "StrategyActionComparisonConditionSchemaSource_WorkflowContext",
        "StrategyActionComparisonConditionSchemaSource_Literal",
        "StrategyActionComparisonConditionSchemaSource_Template",
        "StrategyActionComparisonConditionSchemaSource_JsonTemplate",
        "StrategyActionComparisonConditionSchemaSource_AnalysisParameter",
        "StrategyActionComparisonConditionSchemaSource_MergedAnalysisParameter",
        "StrategyActionComparisonConditionSchemaSource_ComputedParameter",
        "StrategyActionComparisonConditionSchemaSource_ActionResult",
        "DraftSetupResource",
        "DraftSetupResourceChoice_Existing",
        "DraftSetupResourceChoice_Create",
        "DraftSetupResourceChoice_Later",
        "RecipeInputField",
        "ResolvedSetupReference",
        "RecipeCapabilityDefinition",
        "RecipePropertyPolicy",
        "ExistingResourceChoice",
        "CreateResourceChoice",
        "LaterResourceChoice",
        "PublicAutomationInput",
        "StrategyActivationDependency",
        "StrategyValidationWarning",
        "BulkRunSpacing",
        "BulkRunRow",
        "PublicBulkRunResultRow",
        "PublicBulkRunPreviewRow",
        "ConfigurationPublicationStatus",
        "StrategyConfiguration",
        "ConfigurationPublisher",
        "ConfigurationBlocker",
        "ConfigurationDependency",
        "RecipeSlot",
        "IncomingAnalysisField",
        "StrategyCapabilityAppProjection",
        "StrategyCapabilityProjection",
        "StrategyCapabilityPropertyProjection",
        "StrategyCapabilityPropertyBundleProjection",
        "StrategyCapabilityOptionProjection",
        "StrategyCapabilityProviderProjection",
        "ConversationProvider",
        "ConversationOutcomes",
        "CommunicationDelivery",
        "CommunicationAnalysisReference",
        "TranscriptContent",
        "MessageContent",
        "EmailContent",
        "TranscriptTurn",
        "ConversationProviderAnalysis",
        "ConfiguredCapabilityInputProperty",
        "NativeConnectionConfig",
        "ApiConfigValidator",
        "AutotaskTaskNoteConfig",
        "AutotaskCreateTicketConfig",
        "AutotaskLoadAdditionalDataConfig",
        "AutotaskFallbackFieldMap",
        "AutotaskPriorityRule",
        "AccessKeyIdentity",
        "PublicDeployment",
        "PipedreamCatalogApp",
        "PipedreamCatalogCategory",
        "StrategyRecipeSchema",
        "RecipeConnectionRequirement",
        "RecipeSetupChoices",
        "RecipeSetupChoicesResourcesValue_Existing",
        "RecipeSetupChoicesResourcesValue_Create",
        "RecipeSetupChoicesResourcesValue_Later",
        "RecipeSetupIssue",
        "PublicRunGroupRow",
        "StrategyRunAcknowledgmentState",
        "PublicRunReviewControls",
        "StrategyAnalysisResult",
        "StrategyMergedAnalysisResult",
        "StrategyComputedResult",
        "StrategyAnalysisParameter",
        "AnalysisDefinition",
        "AnalysisCorrectionHistory",
        "StrategyMergedAnalysisParameter",
        "MergedAnalysisSource",
        "StrategyComputedParameter",
        "StrategyAnalysisChange",
        "StrategyAnalysisAddition",
        "StrategyMergedAnalysisAddition",
        "PublicRunDispatch",
        "CommunicationAttempt",
    }
)

_INTERNAL_NAMES = frozenset(
    {
        "ApiErrorDetailData",
        "PublicApiSuspensionErrorData",
        "ActionsRerunCreateBadRequestResponseData",
        "ActionsRerunCreateForbiddenResponseData",
        "ActionsRerunCreateServiceUnavailableResponseData",
        "ActionsResumeCreateBadRequestResponseData",
        "ActionsResumeCreateForbiddenResponseData",
        "ActionReplacementErrorData",
        "ActionsSkipCreateForbiddenResponseData",
        "AutomationsListBadRequestResponseData",
        "AutomationsListForbiddenResponseData",
        "AutomationsCreateBadRequestResponseData",
        "AutomationsCreateForbiddenResponseData",
        "AutomationsPartialUpdateBadRequestResponseData",
        "AutomationsPartialUpdateForbiddenResponseData",
        "AutomationsActivationPreflightRetrieveBadRequestResponseData",
        "AutomationsActivationPreflightRetrieveForbiddenResponseData",
        "AutomationsBulkRunsCreateBadRequestResponseData",
        "AutomationsBulkRunsCreateForbiddenResponseData",
        "AutomationsBulkRunsValidateCreateBadRequestResponseData",
        "AutomationsBulkRunsValidateCreateForbiddenResponseData",
        "AutomationsConfigurationRetrieveForbiddenResponseData",
        "AutomationsConfigurationUpdateBadRequestResponseData",
        "AutomationsConfigurationUpdateForbiddenResponseData",
        "AutomationsConfigurationPreflightCreateBadRequestResponseData",
        "AutomationsConfigurationPreflightCreateForbiddenResponseData",
        "AutomationsConfigurationPublishCreateBadRequestResponseData",
        "AutomationsConfigurationPublishCreateForbiddenResponseData",
        "AutomationsConfigurationVersionsRetrieveForbiddenResponseData",
        "AutomationsDisableCreateBadRequestResponseData",
        "AutomationsDisableCreateForbiddenResponseData",
        "AutomationsEnableCreateBadRequestResponseData",
        "AutomationsEnableCreateForbiddenResponseData",
        "AutomationsMetadataPartialUpdateBadRequestResponseData",
        "AutomationsMetadataPartialUpdateForbiddenResponseData",
        "AutomationsRunsCreateBadRequestResponseData",
        "AutomationsRunsCreateForbiddenResponseData",
        "AutomationsSetupOptionsCreateBadRequestResponseData",
        "AutomationsSetupOptionsCreateForbiddenResponseData",
        "AutomationsValidateCreateBadRequestResponseData",
        "AutomationsValidateCreateForbiddenResponseData",
        "CapabilitiesAppsRetrieveBadRequestResponseData",
        "CapabilitiesAppsRetrieveForbiddenResponseData",
        "CapabilitiesComponentsRetrieveBadRequestResponseData",
        "CapabilitiesComponentsRetrieveForbiddenResponseData",
        "CapabilitiesComponentsConfigurationRetrieveBadRequestResponseData",
        "CapabilitiesComponentsConfigurationRetrieveForbiddenResponseData",
        "CapabilitiesComponentsConfigurationBundleRetrieveBadRequestResponseData",
        "CapabilitiesComponentsConfigurationBundleRetrieveForbiddenResponseData",
        "CapabilitiesComponentsPropertiesOptionsRetrieveBadRequestResponseData",
        "CapabilitiesComponentsPropertiesOptionsRetrieveForbiddenResponseData",
        "CapabilitiesProvidersRetrieveForbiddenResponseData",
        "CommunicationRecordsRetrieveBadRequestResponseData",
        "ConfiguredCapabilitiesListBadRequestResponseData",
        "ConfiguredCapabilitiesListForbiddenResponseData",
        "ConfiguredCapabilitiesCreateBadRequestResponseData",
        "ConfiguredCapabilitiesCreateForbiddenResponseData",
        "ConfiguredCapabilitiesRetrieveBadRequestResponseData",
        "ConfiguredCapabilitiesRetrieveForbiddenResponseData",
        "ConfiguredCapabilitiesPartialUpdateBadRequestResponseData",
        "ConfiguredCapabilitiesPartialUpdateForbiddenResponseData",
        "ConfiguredCapabilitiesDeployCreateBadRequestResponseData",
        "ConfiguredCapabilitiesDeployCreateForbiddenResponseData",
        "StrategyConfiguredCapabilityDeploymentErrorData",
        "ConnectionsListBadRequestResponseData",
        "ConnectionsListForbiddenResponseData",
        "ConnectionsCreateBadRequestResponseData",
        "ConnectionsCreateForbiddenResponseData",
        "ConnectionsRetrieveForbiddenResponseData",
        "ConnectionsSecretUpdateBadRequestResponseData",
        "ConnectionsSecretUpdateForbiddenResponseData",
        "ConnectionsValidateCreateBadRequestResponseData",
        "ConnectionsValidateCreateForbiddenResponseData",
        "PipedreamAccountsSyncCreateBadRequestResponseData",
        "PipedreamAccountsSyncCreateForbiddenResponseData",
        "PipedreamAppsCatalogRetrieveForbiddenResponseData",
        "PipedreamConnectSessionsRetrieveForbiddenResponseData",
        "PipedreamConnectTokenCreateBadRequestResponseData",
        "PipedreamConnectTokenCreateForbiddenResponseData",
        "RecipesCreateBadRequestResponseData",
        "RecipesCreateForbiddenResponseData",
        "RecipesPrepareCreateBadRequestResponseData",
        "RecipesPrepareCreateForbiddenResponseData",
        "RecipesSlotOptionsCreateBadRequestResponseData",
        "RecipesSlotOptionsCreateForbiddenResponseData",
        "RunGroupsListBadRequestResponseData",
        "RunGroupsCancelCreateForbiddenResponseData",
        "RunGroupsMetadataPartialUpdateBadRequestResponseData",
        "RunGroupsMetadataPartialUpdateForbiddenResponseData",
        "RunGroupsPauseCreateForbiddenResponseData",
        "RunGroupsResumeCreateForbiddenResponseData",
        "RunsListBadRequestResponseData",
        "RunsAcknowledgeCreateBadRequestResponseData",
        "RunsAcknowledgeCreateForbiddenResponseData",
        "RunsAnalysisPartialUpdateBadRequestResponseData",
        "RunsAnalysisPartialUpdateForbiddenResponseData",
        "RunsCancelCreateForbiddenResponseData",
        "RunsMetadataPartialUpdateBadRequestResponseData",
        "RunsMetadataPartialUpdateForbiddenResponseData",
        "RunsResumeReviewCreateBadRequestResponseData",
        "RunsResumeReviewCreateForbiddenResponseData",
    }
)

__all__ = [name for name in _MODEL_TO_MODULE if name not in _INTERNAL_NAMES]

_rebuilt = False


class _CompletionState(threading.local):
    def __init__(self):
        self.pending = []
        self.running = False


_completion = _CompletionState()
_unsettled = []


def _load(name):
    module = _MODEL_TO_MODULE.get(name)
    if module is None:
        return None
    obj = getattr(importlib.import_module("." + module, __name__), name)
    globals()[name] = obj
    return obj


def _rebuild(cls, ns):
    """Rebuild ``cls``, loading on demand whatever its forward refs still need.

    A deferred model can forward-reference a name that is not itself a
    BaseModel — a module-level ``Union`` alias is the common case — and
    no amount of rebuilding the BaseModels brings that alias into ``ns``.
    Pydantic names the one it is missing, so load exactly that and retry
    rather than eagerly importing every model, which is the cost this
    module exists to avoid.

    ``PydanticUndefinedAnnotation`` carries ``.name``; the ``name in ns``
    guard is what terminates the loop, since ``_load`` either adds the
    name or there is nothing more to try. The bound on the iteration count
    is a second belt: it holds even if a future pydantic reports a name
    that never equals the key inserted for it, which would otherwise hang
    an SDK rather than fail it.
    """
    for _ in range(len(_MODEL_TO_MODULE) + 1):
        try:
            # _types_namespace is mandatory: pydantic resolves forward refs
            # against caller-frame locals by default, but we're calling from
            # inside a helper — the names live in this module's globals.
            cls.model_rebuild(_types_namespace=ns)
            return
        except pydantic.PydanticUndefinedAnnotation as missing:
            name = missing.name
            if name in ns:
                return
            try:
                obj = _load(name)
            except Exception:
                return
            if obj is None:
                return
            ns[name] = obj
        except Exception:
            return


def _ensure_rebuilt():
    """Resolve forward refs across every BaseModel in one batched pass.

    Individual model files import their cross-references inside a
    ``TYPE_CHECKING`` block, so at runtime each file's globals contain
    only itself. ``model_rebuild()`` walks the call stack to find
    forward-ref names — calling it from this module once every
    BaseModel has been loaded into our globals is what lets pydantic
    resolve circular refs (the same shape the prior eager-import form
    relied on). Enums, Union types, and error models stay lazy until a
    rebuild asks for one.
    """
    global _rebuilt
    if _rebuilt:
        return
    _rebuilt = True
    for name in _REBUILD_NAMES:
        if name not in globals():
            try:
                _load(name)
            except Exception:
                pass
    ns = dict(_BUILTIN_NAMESPACE)
    ns.update(globals())
    for name in _REBUILD_NAMES:
        cls = globals().get(name)
        if cls is None:
            continue
        _rebuild(cls, ns)


def _complete_models(*classes):
    """Finish the models of an import cycle, called from the bottom of each model's own file.

    A model in a cycle defers its partners to ``TYPE_CHECKING``, so imported by its own submodule
    path it is left half-built and the first ``model_validate`` raises "not fully defined". This
    loads the partners its references name, through ``_rebuild``, and rebuilds every class the
    files it pulled in handed over, so one cycle completes without loading the rest of the package.
    A file imported while a completion is running on the same thread only queues its classes; the
    outermost call settles them all. Each thread completes what it imported itself, so no thread
    waits on another while holding a module's import lock. A class that could not finish yet,
    because a union alias it names was still mid-import, is kept and retried by the next outermost
    call.
    """
    pending = _completion.pending
    pending.extend(classes)
    if _completion.running:
        return
    _completion.running = True
    try:
        ns = dict(_BUILTIN_NAMESPACE)
        ns.update(globals())
        while _unsettled:
            try:
                pending.append(_unsettled.pop())
            except IndexError:
                break
        while pending:
            settled = []
            while pending:
                cls = pending.pop()
                if not (isinstance(cls, type) and issubclass(cls, pydantic.BaseModel)):
                    continue
                ns.setdefault(cls.__name__, cls)
                settled.append(cls)
                _rebuild(cls, ns)
            for cls in settled:
                if not cls.__pydantic_complete__:
                    _rebuild(cls, ns)
                if not cls.__pydantic_complete__:
                    _unsettled.append(cls)
    finally:
        _completion.running = False


def __getattr__(name):
    if name not in _MODEL_TO_MODULE:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    obj = _load(name)
    if name in _REBUILD_NAMES:
        _ensure_rebuilt()
    return obj


def __dir__():
    return sorted(set(globals()).union(_MODEL_TO_MODULE))
