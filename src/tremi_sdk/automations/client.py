from typing import Any, Optional, cast as _typing_cast, Dict, List, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.automations_validate_create_forbidden_response import (
    AutomationsValidateCreateForbiddenResponse_adapter,
)
from ..types.automations_validate_create_bad_request_response import (
    AutomationsValidateCreateBadRequestResponse_adapter,
)
from ..types.automations_test_preview_create_forbidden_response import (
    AutomationsTestPreviewCreateForbiddenResponse_adapter,
)
from ..types.automations_test_preview_create_bad_request_response import (
    AutomationsTestPreviewCreateBadRequestResponse_adapter,
)
from ..types.automations_test_dispatch_create_forbidden_response import (
    AutomationsTestDispatchCreateForbiddenResponse_adapter,
)
from ..types.automations_test_dispatch_create_bad_request_response import (
    AutomationsTestDispatchCreateBadRequestResponse_adapter,
)
from ..types.automations_setup_options_create_forbidden_response import (
    AutomationsSetupOptionsCreateForbiddenResponse_adapter,
)
from ..types.automations_setup_options_create_bad_request_response import (
    AutomationsSetupOptionsCreateBadRequestResponse_adapter,
)
from ..types.automations_runs_create_forbidden_response import (
    AutomationsRunsCreateForbiddenResponse_adapter,
)
from ..types.automations_runs_create_bad_request_response import (
    AutomationsRunsCreateBadRequestResponse_adapter,
)
from ..types.automations_partial_update_forbidden_response import (
    AutomationsPartialUpdateForbiddenResponse_adapter,
)
from ..types.automations_partial_update_bad_request_response import (
    AutomationsPartialUpdateBadRequestResponse_adapter,
)
from ..types.automations_metadata_partial_update_forbidden_response import (
    AutomationsMetadataPartialUpdateForbiddenResponse_adapter,
)
from ..types.automations_metadata_partial_update_bad_request_response import (
    AutomationsMetadataPartialUpdateBadRequestResponse_adapter,
)
from ..types.automations_list_forbidden_response import (
    AutomationsListForbiddenResponse_adapter,
)
from ..types.automations_list_bad_request_response import (
    AutomationsListBadRequestResponse_adapter,
)
from ..types.automations_enable_create_forbidden_response import (
    AutomationsEnableCreateForbiddenResponse_adapter,
)
from ..types.automations_enable_create_bad_request_response import (
    AutomationsEnableCreateBadRequestResponse_adapter,
)
from ..types.automations_disable_create_forbidden_response import (
    AutomationsDisableCreateForbiddenResponse_adapter,
)
from ..types.automations_disable_create_bad_request_response import (
    AutomationsDisableCreateBadRequestResponse_adapter,
)
from ..types.automations_create_forbidden_response import (
    AutomationsCreateForbiddenResponse_adapter,
)
from ..types.automations_create_bad_request_response import (
    AutomationsCreateBadRequestResponse_adapter,
)
from ..types.automations_configuration_versions_retrieve_forbidden_response import (
    AutomationsConfigurationVersionsRetrieveForbiddenResponse_adapter,
)
from ..types.automations_configuration_update_forbidden_response import (
    AutomationsConfigurationUpdateForbiddenResponse_adapter,
)
from ..types.automations_configuration_update_bad_request_response import (
    AutomationsConfigurationUpdateBadRequestResponse_adapter,
)
from ..types.automations_configuration_retrieve_forbidden_response import (
    AutomationsConfigurationRetrieveForbiddenResponse_adapter,
)
from ..types.automations_configuration_publish_create_forbidden_response import (
    AutomationsConfigurationPublishCreateForbiddenResponse_adapter,
)
from ..types.automations_configuration_publish_create_bad_request_response import (
    AutomationsConfigurationPublishCreateBadRequestResponse_adapter,
)
from ..types.automations_configuration_preflight_create_forbidden_response import (
    AutomationsConfigurationPreflightCreateForbiddenResponse_adapter,
)
from ..types.automations_configuration_preflight_create_bad_request_response import (
    AutomationsConfigurationPreflightCreateBadRequestResponse_adapter,
)
from ..types.automations_bulk_runs_validate_create_forbidden_response import (
    AutomationsBulkRunsValidateCreateForbiddenResponse_adapter,
)
from ..types.automations_bulk_runs_validate_create_bad_request_response import (
    AutomationsBulkRunsValidateCreateBadRequestResponse_adapter,
)
from ..types.automations_bulk_runs_create_forbidden_response import (
    AutomationsBulkRunsCreateForbiddenResponse_adapter,
)
from ..types.automations_bulk_runs_create_bad_request_response import (
    AutomationsBulkRunsCreateBadRequestResponse_adapter,
)
from ..types.automations_activation_preflight_retrieve_forbidden_response import (
    AutomationsActivationPreflightRetrieveForbiddenResponse_adapter,
)
from ..types.automations_activation_preflight_retrieve_bad_request_response import (
    AutomationsActivationPreflightRetrieveBadRequestResponse_adapter,
)
from ..types import (
    ApiErrorDetail,
    AutomationsActivationPreflightRetrieveBadRequestResponse,
    AutomationsActivationPreflightRetrieveForbiddenResponse,
    AutomationsBulkRunsCreateBadRequestResponse,
    AutomationsBulkRunsCreateForbiddenResponse,
    AutomationsBulkRunsValidateCreateBadRequestResponse,
    AutomationsBulkRunsValidateCreateForbiddenResponse,
    AutomationsConfigurationPreflightCreateBadRequestResponse,
    AutomationsConfigurationPreflightCreateForbiddenResponse,
    AutomationsConfigurationPublishCreateBadRequestResponse,
    AutomationsConfigurationPublishCreateForbiddenResponse,
    AutomationsConfigurationRetrieveForbiddenResponse,
    AutomationsConfigurationUpdateBadRequestResponse,
    AutomationsConfigurationUpdateForbiddenResponse,
    AutomationsConfigurationVersionsRetrieveForbiddenResponse,
    AutomationsCreateBadRequestResponse,
    AutomationsCreateForbiddenResponse,
    AutomationsDisableCreateBadRequestResponse,
    AutomationsDisableCreateForbiddenResponse,
    AutomationsEnableCreateBadRequestResponse,
    AutomationsEnableCreateForbiddenResponse,
    AutomationsListBadRequestResponse,
    AutomationsListForbiddenResponse,
    AutomationsListRequestOrdering,
    AutomationsMetadataPartialUpdateBadRequestResponse,
    AutomationsMetadataPartialUpdateForbiddenResponse,
    AutomationsPartialUpdateBadRequestResponse,
    AutomationsPartialUpdateForbiddenResponse,
    AutomationsRunsCreateBadRequestResponse,
    AutomationsRunsCreateForbiddenResponse,
    AutomationsSetupOptionsCreateBadRequestResponse,
    AutomationsSetupOptionsCreateForbiddenResponse,
    AutomationsTestDispatchCreateBadRequestResponse,
    AutomationsTestDispatchCreateForbiddenResponse,
    AutomationsTestPreviewCreateBadRequestResponse,
    AutomationsTestPreviewCreateForbiddenResponse,
    AutomationsValidateCreateBadRequestResponse,
    AutomationsValidateCreateForbiddenResponse,
    BulkRunRow,
    BulkRunSpacing,
    ConfigurationDraftToken,
    ConfigurationPreflight,
    ConfigurationPublicationRequest,
    DraftSetupOptions,
    PaginatedPublicAutomationSummaryList,
    PatchedPublicAutomationMetadataRequest,
    PatchedRunMetadataPatch,
    PublicApiSuspensionError,
    PublicAutomationCreateRequest,
    PublicAutomationDetail,
    PublicAutomationMetadata,
    PublicAutomationRunReceipt,
    PublicAutomationRunRequest,
    PublicAutomationSummary,
    PublicBulkRunPreview,
    PublicBulkRunRequest,
    PublicBulkRunResult,
    PublicDraftSetupOption,
    PublicTestDispatchReceipt,
    PublicTestPreviewResult,
    RecipeSlot,
    RecipeSource,
    RunMetadataPatch,
    StrategyActivationPreflight,
    StrategyActivationRequest,
    StrategyConfiguration,
    StrategyConfigurationSaveRequest,
    StrategyConfigurationState,
    StrategyConfigurationVersion,
    StrategyDraftConfigSchema,
    StrategyDraftSetupSchema,
    StrategyTestDispatch,
    StrategyTestPreview,
    StrategyValidationRequest,
    StrategyValidationResponse,
)
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.transport.api_error import ApiError
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import TremiApiEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class AutomationsClient(BaseService):
    """
    Fern-style resource client for AutomationsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._list_config: SdkConfig = {}
        self._create_config: SdkConfig = {}
        self._retrieve_config: SdkConfig = {}
        self._partial_update_config: SdkConfig = {}
        self._activation_preflight_retrieve_config: SdkConfig = {}
        self._bulk_runs_create_config: SdkConfig = {}
        self._bulk_runs_validate_create_config: SdkConfig = {}
        self._configuration_retrieve_config: SdkConfig = {}
        self._configuration_update_config: SdkConfig = {}
        self._configuration_preflight_create_config: SdkConfig = {}
        self._configuration_publish_create_config: SdkConfig = {}
        self._configuration_versions_retrieve_config: SdkConfig = {}
        self._disable_create_config: SdkConfig = {}
        self._enable_create_config: SdkConfig = {}
        self._metadata_partial_update_config: SdkConfig = {}
        self._runs_create_config: SdkConfig = {}
        self._test_dispatch_create_config: SdkConfig = {}
        self._test_preview_create_config: SdkConfig = {}
        self._setup_options_create_config: SdkConfig = {}
        self._validate_create_config: SdkConfig = {}

    def set_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_config = config
        return self

    def set_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._create_config = config
        return self

    def set_retrieve_config(self, config: SdkConfig):
        """
        Sets method-level configuration for retrieve.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._retrieve_config = config
        return self

    def set_partial_update_config(self, config: SdkConfig):
        """
        Sets method-level configuration for partial_update.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._partial_update_config = config
        return self

    def set_activation_preflight_retrieve_config(self, config: SdkConfig):
        """
        Sets method-level configuration for activation_preflight_retrieve.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._activation_preflight_retrieve_config = config
        return self

    def set_bulk_runs_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for bulk_runs_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._bulk_runs_create_config = config
        return self

    def set_bulk_runs_validate_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for bulk_runs_validate_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._bulk_runs_validate_create_config = config
        return self

    def set_configuration_retrieve_config(self, config: SdkConfig):
        """
        Sets method-level configuration for configuration_retrieve.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._configuration_retrieve_config = config
        return self

    def set_configuration_update_config(self, config: SdkConfig):
        """
        Sets method-level configuration for configuration_update.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._configuration_update_config = config
        return self

    def set_configuration_preflight_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for configuration_preflight_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._configuration_preflight_create_config = config
        return self

    def set_configuration_publish_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for configuration_publish_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._configuration_publish_create_config = config
        return self

    def set_configuration_versions_retrieve_config(self, config: SdkConfig):
        """
        Sets method-level configuration for configuration_versions_retrieve.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._configuration_versions_retrieve_config = config
        return self

    def set_disable_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for disable_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._disable_create_config = config
        return self

    def set_enable_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for enable_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._enable_create_config = config
        return self

    def set_metadata_partial_update_config(self, config: SdkConfig):
        """
        Sets method-level configuration for metadata_partial_update.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._metadata_partial_update_config = config
        return self

    def set_runs_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for runs_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._runs_create_config = config
        return self

    def set_test_dispatch_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for test_dispatch_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._test_dispatch_create_config = config
        return self

    def set_test_preview_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for test_preview_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._test_preview_create_config = config
        return self

    def set_setup_options_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for setup_options_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._setup_options_create_config = config
        return self

    def set_validate_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for validate_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._validate_create_config = config
        return self

    @property
    def with_raw_response(self) -> "RawAutomationsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawAutomationsClient(self)

    @cast_models
    def list(
        self,
        *,
        limit: Optional[int] = SENTINEL,
        metadata: Optional[str] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        ordering: Optional[List[AutomationsListRequestOrdering]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PaginatedPublicAutomationSummaryList:
        """
        List automations and their current metadata across all lifecycle statuses in the key's organization. Each summary includes published input declarations. A null `published_version` means no publication. A numbered publication can have an empty `inputs` array. Use `metadata` to filter the results before pagination. Results are sorted by name by default. Set `ordering` to `created_at` or `updated_at` to sort by those timestamps. Prefix either field with `-` for descending order.

        Minimum key scope is **Read**.

        Parameters
        ----------
        limit : typing.Optional[int]
            Number of results to return per page.

        metadata : typing.Optional[str]
            URL-encoded JSON object for typed or nested matches. Every supplied value must be contained in saved metadata. Objects may have extra keys. Arrays may have extra elements, and element order and duplicates do not affect the match. A JSON string is distinct from a number, boolean or null. Send one metadata filter per request.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        ordering : typing.Optional[typing.Sequence[AutomationsListRequestOrdering]]
            Ordering

            * `created_at` - Created at
            * `-created_at` - Created at (descending)
            * `updated_at` - Updated at
            * `-updated_at` - Updated at (descending)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedPublicAutomationSummaryList
            Paginated automation summaries.

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.automations.list(
            limit=5,
            metadata="{\\"source\\":{\\"system\\":\\"crm\\"},\\"tags\\":[\\"follow-up\\"],\\"reviewed\\":false}",
            offset=6,
            ordering=[
                "-created_at"
            ],
        )
        """

        Validator(int).is_optional().validate(limit, "limit")
        Validator(str).is_optional().validate(metadata, "metadata")
        Validator(int).is_optional().validate(offset, "offset")
        Validator(AutomationsListRequestOrdering).is_array().is_optional().validate(
            ordering, "ordering"
        )

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/automations/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_query("limit", limit)
            .add_query("metadata", metadata)
            .add_query("offset", offset)
            .add_query("ordering", ordering, explode=False)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PaginatedPublicAutomationSummaryList,
            (
                None
                if response in (b"", "")
                else (
                    PaginatedPublicAutomationSummaryList.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        PaginatedPublicAutomationSummaryList, response
                    )
                )
            ),
        )

    @cast_models
    def create(
        self,
        *,
        name: str,
        config: StrategyDraftConfigSchema,
        description: Optional[str] = SENTINEL,
        draft_setup: Optional[StrategyDraftSetupSchema] = SENTINEL,
        recipe_source: Optional[RecipeSource] = SENTINEL,
        creation_key: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PublicAutomationSummary:
        """
        Create a draft from a JSON automation configuration. Incomplete choices and stale communication references can be saved. Validate the configuration to see which findings must be resolved before publication.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        name : str
            Organization-visible name for this Strategy blueprint.

        config : StrategyDraftConfigSchema
            A complete authoring definition with explicit pending resource references.

        description : typing.Optional[str]
            Optional explanation of the objective and intended use.

        draft_setup : typing.Optional[StrategyDraftSetupSchema]
            Setup resources and bindings that still need to be reviewed for this draft.

        recipe_source : typing.Optional[RecipeSource]
            Identify an already prepared recipe when saving a local edited workflow.

        creation_key : typing.Optional[str]
            Caller-generated UUID used to retry creation of the same draft without creating duplicates.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicAutomationSummary

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.automations.create(
            name="Send a follow-up email",
            config={
                "schema_version": 1,
                "inputs": [
                    {
                        "key": "email",
                        "label": "Email address",
                        "type": "email"
                    }
                ],
                "trigger": {
                    "type": "manual"
                },
                "pursuit": {
                    "destinations": {
                        "email_input": "email"
                    },
                    "steps": [
                        {
                            "key": "follow_up",
                            "channel": "email",
                            "subject": "Follow-up",
                            "body": "Thanks for your time."
                        }
                    ]
                },
                "completion": {}
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = PublicAutomationCreateRequest(
            name=name,
            config=config,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "description": description,
                        "draft_setup": draft_setup,
                        "recipe_source": recipe_source,
                        "creation_key": creation_key,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(PublicAutomationCreateRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/automations/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(415, ApiErrorDetail)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicAutomationSummary,
            (
                None
                if response in (b"", "")
                else (
                    PublicAutomationSummary.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicAutomationSummary, response)
                )
            ),
        )

    @cast_models
    def retrieve(
        self, automation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> PublicAutomationDetail:
        """
        Read the published version and its input keys, types, required status, and any choices. Use these keys when starting a run or mapping the inputs of a Run Workflow action. When scheduled_at_input names an input, supply the future first outreach time through that input. Otherwise the run request can carry scheduled_at directly. Use published_steps with Read / Run or higher to identify one communication to test. An unpublished automation has no published input contract. Metadata reports the current workspace annotations regardless of the publication.

        Minimum key scope is **Read**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicAutomationDetail

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.automations.retrieve(
            automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(automation_id, "automation_id")

        resolved_config = self._get_resolved_config(
            self._retrieve_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/automations/{{automation_id}}/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("automation_id", automation_id)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicAutomationDetail,
            (
                None
                if response in (b"", "")
                else (
                    PublicAutomationDetail.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicAutomationDetail, response)
                )
            ),
        )

    @cast_models
    def partial_update(
        self,
        automation_id: str,
        *,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PublicAutomationMetadata:
        """
        Change the name or description of an automation. Omitted fields retain their current values. To change caller-owned JSON instead, [update automation metadata](https://app.tremi.ai/api/public/v1/#tag/automations/operation/automations_metadata_partial_update).

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        name : typing.Optional[str]
            Organization-visible name for this Strategy blueprint.

        description : typing.Optional[str]
            Optional explanation of the objective and intended use.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicAutomationMetadata

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.automations.partial_update(
            automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(automation_id, "automation_id")

        resolved_config = self._get_resolved_config(
            self._partial_update_config, request_options
        )

        request_body = PatchedPublicAutomationMetadataRequest(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"name": name, "description": description}.items()
                    if v is not SENTINEL
                }
            )
        )
        Validator(PatchedPublicAutomationMetadataRequest).is_optional().validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/automations/{{automation_id}}/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("automation_id", automation_id)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(415, ApiErrorDetail)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicAutomationMetadata,
            (
                None
                if response in (b"", "")
                else (
                    PublicAutomationMetadata.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicAutomationMetadata, response)
                )
            ),
        )

    @cast_models
    def activation_preflight_retrieve(
        self,
        automation_id: str,
        *,
        expected_draft_revision: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> StrategyActivationPreflight:
        """
        Inspect the published version for issues that must be resolved before enabling it. Supply expected_draft_revision to review a draft candidate for publication and activation together. Advisory warnings stay separate from activation issues.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        expected_draft_revision : typing.Optional[int]
            Revision of the draft being reviewed. Use draft_revision from the last configuration read to detect intervening edits.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyActivationPreflight

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.automations.activation_preflight_retrieve(
            automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            expected_draft_revision=2,
        )
        """

        Validator(str).validate(automation_id, "automation_id")
        Validator(int).is_optional().validate(
            expected_draft_revision, "expected_draft_revision"
        )

        resolved_config = self._get_resolved_config(
            self._activation_preflight_retrieve_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/automations/{{automation_id}}/activation-preflight/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("automation_id", automation_id)
            .add_query("expected_draft_revision", expected_draft_revision)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            StrategyActivationPreflight,
            (
                None
                if response in (b"", "")
                else (
                    StrategyActivationPreflight.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(StrategyActivationPreflight, response)
                )
            ),
        )

    @cast_models
    def bulk_runs_create(
        self,
        automation_id: str,
        *,
        timezone: str,
        spacing: BulkRunSpacing,
        rows: List[BulkRunRow],
        automation_version: int,
        idempotency_key: str,
        group_name: Optional[str] = SENTINEL,
        metadata: Optional[dict] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Union[PublicBulkRunResult, PublicBulkRunResult]:
        """
        Accept all selected rows together for one version of an enabled automation. [Validate the batch](https://app.tremi.ai/api/public/v1/#tag/automations/operation/automations_bulk_runs_validate_create) before submitting the reviewed version, time zone, spacing and rows. Tremi revalidates before accepting the whole batch. Use an explicit offset for local times skipped or repeated by daylight saving. Use `group_id`, when present, to [read current group progress](https://app.tremi.ai/api/public/v1/#tag/run-groups/operation/run_groups_retrieve). Top-level metadata belongs to the batch. Each row can save independent run metadata.

        Keep the same `Idempotency-Key` and batch data when retrying a submission. A newly accepted batch returns HTTP 201 with `Idempotent-Replay: false`. An exact retry returns the original group ID and row-to-run mapping with HTTP 200 and `Idempotent-Replay: true`. Reusing the idempotency key for a different batch in the same scope returns HTTP 409. The scope is specific to the automation and the organization API key's identity. Rotating the existing key's secret preserves that identity. A different API key, even for the same organization, can submit a duplicate batch.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        timezone : str
            IANA timezone used to interpret local dates and times.

        spacing : BulkRunSpacing
            One-time scheduling controls, interpreted before workflow input defaults.

        rows : typing.Sequence[BulkRunRow]
            Each row_id and each position must be unique across the batch, including unselected rows. Only selected rows can produce runs.

        automation_version : int
            Numbered, published automation configuration to execute or inspect.

        idempotency_key : str
            Stable 1–255 character key. An exact retry returns the original receipt.

        group_name : typing.Optional[str]
            Optional workflow group name; blank uses the workflow name and import time.

        metadata : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Caller-owned JSON values stored on the batch as a whole. Each row can supply its own metadata.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Union[PublicBulkRunResult, PublicBulkRunResult]
            The batch receipt includes its group ID and row-to-run mapping. A replay returns the original receipt.

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.automations.bulk_runs_create(
            automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            idempotency_key="Idempotency-Key",
            timezone="timezone",
            spacing={},
            rows=[
                {
                    "row_id": "row_id",
                    "position": 0,
                    "inputs": {}
                }
            ],
            automation_version=1,
        )
        """

        Validator(str).validate(automation_id, "automation_id")
        Validator(str).validate(idempotency_key, "idempotency_key")

        resolved_config = self._get_resolved_config(
            self._bulk_runs_create_config, request_options
        )

        request_body = PublicBulkRunRequest(
            timezone=timezone,
            spacing=spacing,
            rows=rows,
            automation_version=automation_version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"group_name": group_name, "metadata": metadata}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(PublicBulkRunRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/automations/{{automation_id}}/bulk-runs/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header("Idempotency-Key", idempotency_key)
            .add_path("automation_id", automation_id)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(415, ApiErrorDetail)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        if status in {200, 201} and response in (b"", ""):
            return _typing_cast(Union[PublicBulkRunResult, PublicBulkRunResult], None)
        if status == 200:
            return _typing_cast(
                Union[PublicBulkRunResult, PublicBulkRunResult],
                (
                    None
                    if response in (b"", "")
                    else (
                        PublicBulkRunResult.model_validate(response)
                        if should_validate_response(resolved_config)
                        else construct_lenient(PublicBulkRunResult, response)
                    )
                ),
            )
        if status == 201:
            return _typing_cast(
                Union[PublicBulkRunResult, PublicBulkRunResult],
                (
                    None
                    if response in (b"", "")
                    else (
                        PublicBulkRunResult.model_validate(response)
                        if should_validate_response(resolved_config)
                        else construct_lenient(PublicBulkRunResult, response)
                    )
                ),
            )
        raise ApiError("Error on deserializing the response.", status, response)

    @cast_models
    def bulk_runs_validate_create(
        self,
        automation_id: str,
        *,
        timezone: str,
        spacing: BulkRunSpacing,
        rows: List[BulkRunRow],
        automation_version: int,
        group_name: Optional[str] = SENTINEL,
        metadata: Optional[dict] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PublicBulkRunPreview:
        """
        Preview selected rows and effective schedules without creating runs. Provide an IANA time zone and an explicit offset for local times skipped or repeated by a daylight saving transition. HTTP 200 can contain `valid: false`. Review the top-level and per-row errors before you [submit the same batch](https://app.tremi.ai/api/public/v1/#tag/automations/operation/automations_bulk_runs_create).

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        timezone : str
            IANA timezone used to interpret local dates and times.

        spacing : BulkRunSpacing
            One-time scheduling controls, interpreted before workflow input defaults.

        rows : typing.Sequence[BulkRunRow]
            Each row_id and each position must be unique across the batch, including unselected rows. Only selected rows can produce runs.

        automation_version : int
            Numbered, published automation configuration to execute or inspect.

        group_name : typing.Optional[str]
            Optional workflow group name; blank uses the workflow name and import time.

        metadata : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Caller-owned JSON values stored on the batch as a whole. Each row can supply its own metadata.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicBulkRunPreview

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.automations.bulk_runs_validate_create(
            automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            timezone="timezone",
            spacing={},
            rows=[
                {
                    "row_id": "row_id",
                    "position": 0,
                    "inputs": {}
                }
            ],
            automation_version=1,
        )
        """

        Validator(str).validate(automation_id, "automation_id")

        resolved_config = self._get_resolved_config(
            self._bulk_runs_validate_create_config, request_options
        )

        request_body = PublicBulkRunRequest(
            timezone=timezone,
            spacing=spacing,
            rows=rows,
            automation_version=automation_version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"group_name": group_name, "metadata": metadata}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(PublicBulkRunRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/automations/{{automation_id}}/bulk-runs/validate/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("automation_id", automation_id)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(415, ApiErrorDetail)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicBulkRunPreview,
            (
                None
                if response in (b"", "")
                else (
                    PublicBulkRunPreview.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicBulkRunPreview, response)
                )
            ),
        )

    @cast_models
    def configuration_retrieve(
        self, automation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> StrategyConfigurationState:
        """
        Read the published configuration and any saved draft. If no draft exists, `draft` is null. Copy the current `draft_revision` into `expected_draft_revision` when you save or publish an edit. Provider credentials are write-only.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyConfigurationState

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.automations.configuration_retrieve(
            automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(automation_id, "automation_id")

        resolved_config = self._get_resolved_config(
            self._configuration_retrieve_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/automations/{{automation_id}}/configuration/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("automation_id", automation_id)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            StrategyConfigurationState,
            (
                None
                if response in (b"", "")
                else (
                    StrategyConfigurationState.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(StrategyConfigurationState, response)
                )
            ),
        )

    @cast_models
    def configuration_update(
        self,
        automation_id: str,
        *,
        expected_draft_revision: int,
        configuration: StrategyConfiguration,
        request_options: Optional[RequestOptions] = None,
    ) -> StrategyConfigurationState:
        """
        [Read the automation configuration](https://app.tremi.ai/api/public/v1/#tag/automations/operation/automations_configuration_retrieve) and copy its `draft_revision` into `expected_draft_revision`. Submit the reviewed draft under `configuration`. The published version stays available to live runs. If HTTP 409 reports that the draft changed, read it again and review the intervening edits before saving with the new revision.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        expected_draft_revision : int
            Copy draft_revision from the configuration you reviewed. If someone saves another edit first, refresh the draft and review the changes before submitting again.

        configuration : StrategyConfiguration
            Workflow settings saved independently of the live identity.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyConfigurationState

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.automations.configuration_update(
            automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            expected_draft_revision=1,
            configuration={
                "config": {
                    "inputs": [
                        {
                            "key": "key",
                            "label": "label",
                            "type": "string"
                        }
                    ],
                    "trigger": {},
                    "pursuit": {
                        "destinations": {},
                        "steps": [
                            {
                                "key": "key",
                                "body": "body"
                            }
                        ]
                    },
                    "completion": {},
                    "completion_action": {
                        "http_request": {
                            "success_codes": "200-299"
                        }
                    },
                    "completion_actions": [
                        {
                            "http_request": {
                                "success_codes": "200-299"
                            },
                            "key": "key"
                        }
                    ]
                },
                "draft_setup": {
                    "input_fields": [
                        {
                            "value_type": "string",
                            "key": "key",
                            "action_key": "action_key",
                            "path": [
                                "path"
                            ]
                        }
                    ]
                }
            },
        )
        """

        Validator(str).validate(automation_id, "automation_id")

        resolved_config = self._get_resolved_config(
            self._configuration_update_config, request_options
        )

        request_body = StrategyConfigurationSaveRequest(
            expected_draft_revision=expected_draft_revision, configuration=configuration
        )
        Validator(StrategyConfigurationSaveRequest).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/automations/{{automation_id}}/configuration/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("automation_id", automation_id)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(415, ApiErrorDetail)
            .serialize()
            .set_method("PUT")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            StrategyConfigurationState,
            (
                None
                if response in (b"", "")
                else (
                    StrategyConfigurationState.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(StrategyConfigurationState, response)
                )
            ),
        )

    @cast_models
    def configuration_preflight_create(
        self,
        automation_id: str,
        *,
        expected_draft_revision: int,
        request_options: Optional[RequestOptions] = None,
    ) -> ConfigurationPreflight:
        """
        Inspect the exact draft revision before publishing. Blocking warnings also appear in blockers. You can publish with advisory warnings when can_publish is true.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        expected_draft_revision : int
            Copy draft_revision from the configuration you reviewed. If someone saves another edit first, refresh the draft and review the changes before submitting again.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConfigurationPreflight

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.automations.configuration_preflight_create(
            automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            expected_draft_revision=3,
        )
        """

        Validator(str).validate(automation_id, "automation_id")

        resolved_config = self._get_resolved_config(
            self._configuration_preflight_create_config, request_options
        )

        request_body = ConfigurationDraftToken(
            expected_draft_revision=expected_draft_revision
        )
        Validator(ConfigurationDraftToken).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/automations/{{automation_id}}/configuration/preflight/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("automation_id", automation_id)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(415, ApiErrorDetail)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            ConfigurationPreflight,
            (
                None
                if response in (b"", "")
                else (
                    ConfigurationPreflight.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ConfigurationPreflight, response)
                )
            ),
        )

    @cast_models
    def configuration_publish_create(
        self,
        automation_id: str,
        *,
        expected_draft_revision: int,
        idempotency_key: str,
        activate: Optional[bool] = SENTINEL,
        dependency_versions: Optional[Dict[str, int]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> StrategyConfigurationState:
        """
        Publish the reviewed draft and optionally enable the automation.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        expected_draft_revision : int
            Copy draft_revision from the configuration you reviewed. If someone saves another edit first, refresh the draft and review the changes before submitting again.

        idempotency_key : str
            Generate a UUID for this publication. If a response is lost, retry the same publication with the same UUID to retrieve its outcome. Use a new UUID for a different publication.

        activate : typing.Optional[bool]
            True enables the automation during successful publication after its activation checks pass. An already enabled automation stays enabled. False, the default, publishes while retaining the current enabled or disabled state. Failed activation leaves the previous published configuration in place.

        dependency_versions : typing.Optional[typing.Dict[str, int]]
            Optional map with configured capability UUIDs as keys and their reviewed positive integer versions as values. When supplied, cover the dependencies reported by preflight. An omitted map leaves publication to run its normal dependency and readiness checks without a caller-supplied version comparison.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyConfigurationState

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.automations.configuration_publish_create(
            automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            expected_draft_revision=2,
            idempotency_key="47efaba0-5dde-418e-956d-7a03bb715aa6",
        )
        """

        Validator(str).validate(automation_id, "automation_id")

        resolved_config = self._get_resolved_config(
            self._configuration_publish_create_config, request_options
        )

        request_body = ConfigurationPublicationRequest(
            expected_draft_revision=expected_draft_revision,
            idempotency_key=idempotency_key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "activate": activate,
                        "dependency_versions": dependency_versions,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(ConfigurationPublicationRequest).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/automations/{{automation_id}}/configuration/publish/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("automation_id", automation_id)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(415, ApiErrorDetail)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            StrategyConfigurationState,
            (
                None
                if response in (b"", "")
                else (
                    StrategyConfigurationState.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(StrategyConfigurationState, response)
                )
            ),
        )

    @cast_models
    def configuration_versions_retrieve(
        self,
        automation_id: str,
        version: int,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> StrategyConfigurationVersion:
        """
        Retrieve the exact published configuration of this automation in your organization. Published versions remain available after later edits or disabling.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        version : int
            Positive integer version from this automation’s published configuration history.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyConfigurationVersion

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.automations.configuration_versions_retrieve(
            automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            version=3,
        )
        """

        Validator(str).validate(automation_id, "automation_id")
        Validator(int).validate(version, "version")

        resolved_config = self._get_resolved_config(
            self._configuration_versions_retrieve_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/automations/{{automation_id}}/configuration/versions/{{version}}/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("automation_id", automation_id)
            .add_path("version", version)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            StrategyConfigurationVersion,
            (
                None
                if response in (b"", "")
                else (
                    StrategyConfigurationVersion.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(StrategyConfigurationVersion, response)
                )
            ),
        )

    @cast_models
    def disable_create(
        self, automation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> PublicAutomationDetail:
        """
        Stop the automation from accepting new runs and return its updated state. Its published configuration remains available to read.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicAutomationDetail

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.automations.disable_create(
            automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(automation_id, "automation_id")

        resolved_config = self._get_resolved_config(
            self._disable_create_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/automations/{{automation_id}}/disable/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("automation_id", automation_id)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .serialize()
            .set_method("POST")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicAutomationDetail,
            (
                None
                if response in (b"", "")
                else (
                    PublicAutomationDetail.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicAutomationDetail, response)
                )
            ),
        )

    @cast_models
    def enable_create(
        self,
        automation_id: str,
        *,
        expected_version: Optional[int] = SENTINEL,
        dependency_versions: Optional[Dict[str, int]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PublicAutomationDetail:
        """
        Enable the reviewed published version so it can accept new runs. Resolve activation issues and confirm the expected version before submitting.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        expected_version : typing.Optional[int]
            Reviewed version to compare with the saved resource before applying the operation.

        dependency_versions : typing.Optional[typing.Dict[str, int]]
            Map each configured capability ID to its version from activation preflight. Pass the reviewed versions to detect changes before enabling the automation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicAutomationDetail

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.automations.enable_create(
            automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(automation_id, "automation_id")

        resolved_config = self._get_resolved_config(
            self._enable_create_config, request_options
        )

        request_body = StrategyActivationRequest(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "expected_version": expected_version,
                        "dependency_versions": dependency_versions,
                    }.items()
                    if v is not SENTINEL
                }
            )
        )
        Validator(StrategyActivationRequest).is_optional().validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/automations/{{automation_id}}/enable/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("automation_id", automation_id)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(415, ApiErrorDetail)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicAutomationDetail,
            (
                None
                if response in (b"", "")
                else (
                    PublicAutomationDetail.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicAutomationDetail, response)
                )
            ),
        )

    @cast_models
    def metadata_partial_update(
        self,
        automation_id: str,
        *,
        metadata: Optional[dict] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> RunMetadataPatch:
        """
        Set caller-chosen metadata keys on this automation in any lifecycle state without changing the draft or published version. Each supplied value replaces its previous value in full. Omitted keys keep their values, and JSON null is stored as a value. Omitting metadata or sending an empty object returns the current metadata without changes.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        metadata : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Caller-chosen keys and JSON values. Each supplied value replaces its prior value.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunMetadataPatch

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.automations.metadata_partial_update(
            automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            metadata={
                "external_system": {
                    "name": "crm"
                },
                "reviewed": True
            },
        )
        """

        Validator(str).validate(automation_id, "automation_id")

        resolved_config = self._get_resolved_config(
            self._metadata_partial_update_config, request_options
        )

        request_body = PatchedRunMetadataPatch(
            **dict[str, Any](
                {k: v for k, v in {"metadata": metadata}.items() if v is not SENTINEL}
            )
        )
        Validator(PatchedRunMetadataPatch).is_optional().validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/automations/{{automation_id}}/metadata/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("automation_id", automation_id)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(415, ApiErrorDetail)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            RunMetadataPatch,
            (
                None
                if response in (b"", "")
                else (
                    RunMetadataPatch.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(RunMetadataPatch, response)
                )
            ),
        )

    @cast_models
    def runs_create(
        self,
        automation_id: str,
        *,
        inputs: dict,
        idempotency_key: str,
        metadata: Optional[dict] = SENTINEL,
        scheduled_at: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Union[PublicAutomationRunReceipt, PublicAutomationRunReceipt]:
        """
        Start or schedule a run of an enabled automation. [Get the enabled automation](https://app.tremi.ai/api/public/v1/#tag/automations/operation/automations_retrieve) for its published input names, types and required values. Send those values in `inputs`. Optional metadata stores caller-chosen keys and JSON values for matching in later reads.

        Keep the same `Idempotency-Key`, inputs, scheduled time, and metadata when retrying a submission. A newly accepted run returns HTTP 201 with `Idempotent-Replay: false`. An exact retry returns the original run receipt with HTTP 200 and `Idempotent-Replay: true`. Reusing the idempotency key for a different run request in the same scope returns HTTP 409. The scope is specific to the automation and the organization API key's identity. Rotating the existing key's secret preserves that identity. A different API key, even for the same organization, can start a duplicate run.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        inputs : typing.Dict[str, typing.Optional[typing.Any]]
            Values keyed by automation input name. Supply the required inputs using the types shown by Get an automation.

        idempotency_key : str
            Stable retry key of 1 to 255 characters. Reuse it with the same inputs, timing, and metadata.

        metadata : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Optional caller-chosen keys and JSON values saved on this run.

        scheduled_at : typing.Optional[str]
            Future first-outreach time with an explicit timezone offset. Use the designated input instead when the workflow config selects one.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Union[PublicAutomationRunReceipt, PublicAutomationRunReceipt]
            The automation run receipt. A replay returns the original receipt.

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.automations.runs_create(
            automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            idempotency_key="Idempotency-Key",
            inputs={},
        )
        """

        Validator(str).validate(automation_id, "automation_id")
        Validator(str).validate(idempotency_key, "idempotency_key")

        resolved_config = self._get_resolved_config(
            self._runs_create_config, request_options
        )

        request_body = PublicAutomationRunRequest(
            inputs=inputs,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "metadata": metadata,
                        "scheduled_at": scheduled_at,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(PublicAutomationRunRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/automations/{{automation_id}}/runs/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header("Idempotency-Key", idempotency_key)
            .add_path("automation_id", automation_id)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(415, ApiErrorDetail)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        if status in {200, 201} and response in (b"", ""):
            return _typing_cast(
                Union[PublicAutomationRunReceipt, PublicAutomationRunReceipt], None
            )
        if status == 200:
            return _typing_cast(
                Union[PublicAutomationRunReceipt, PublicAutomationRunReceipt],
                (
                    None
                    if response in (b"", "")
                    else (
                        PublicAutomationRunReceipt.model_validate(response)
                        if should_validate_response(resolved_config)
                        else construct_lenient(PublicAutomationRunReceipt, response)
                    )
                ),
            )
        if status == 201:
            return _typing_cast(
                Union[PublicAutomationRunReceipt, PublicAutomationRunReceipt],
                (
                    None
                    if response in (b"", "")
                    else (
                        PublicAutomationRunReceipt.model_validate(response)
                        if should_validate_response(resolved_config)
                        else construct_lenient(PublicAutomationRunReceipt, response)
                    )
                ),
            )
        raise ApiError("Error on deserializing the response.", status, response)

    @cast_models
    def test_dispatch_create(
        self,
        automation_id: str,
        *,
        inputs: dict,
        pursuit_step_key: str,
        expected_preview_digest: str,
        idempotency_key: str,
        expected_draft_revision: Optional[int] = SENTINEL,
        expected_published_version: Optional[int] = SENTINEL,
        expected_initial_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Union[PublicTestDispatchReceipt, PublicTestDispatchReceipt]:
        """
        Use the current published version and a key from published_steps for a published test. A draft requires **Read / Run / Create**, including after an exact promotion. Use the draft revision from Get configuration. For an initial saved workflow without a shared draft or publication, also send the automation version as expected_initial_version. A replaced or discarded draft and a superseded publication return HTTP 409. Send the exact reviewed source, inputs and digest. This creates a real, immediately due provider dispatch and may incur costs. Acceptance confirms work was created. Check the run and its attempts for delivery. For an uncertain outcome, retry the identical request with the same Idempotency-Key. HTTP 201 accepts new work and HTTP 200 replays an accepted request even after an edit. Reusing the same key for a different request returns HTTP 409.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        inputs : typing.Dict[str, typing.Optional[typing.Any]]
            Values by input key from the reviewed preview. Use an empty object if all fields have defaults.

        pursuit_step_key : str
            Stable key of the selected communication.

        expected_preview_digest : str
            Digest returned by the rendered preview. Refresh the preview when values, sender or content change.

        idempotency_key : str
            Caller-scoped retry key of 1 to 255 characters. Reuse only for an identical test.

        expected_draft_revision : typing.Optional[int]
            Reviewed draft revision, including zero. Requires Read / Run / Create. Omit for a published test.

        expected_published_version : typing.Optional[int]
            Reviewed current publication. Omit for a draft test. A newer publication invalidates this selection.

        expected_initial_version : typing.Optional[int]
            Required only for an initial saved configuration with no shared draft or publication. Use the automation version alongside the draft revision.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Union[PublicTestDispatchReceipt, PublicTestDispatchReceipt]

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.automations.test_dispatch_create(
            automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            idempotency_key="Idempotency-Key",
            inputs={},
            pursuit_step_key="pursuit_step_key",
            expected_preview_digest="1966924365d7cbc668afcc4a02c0b8fafc178e0b6317d5b6f7c65b4705a597e9",
        )
        """

        Validator(str).validate(automation_id, "automation_id")
        Validator(str).validate(idempotency_key, "idempotency_key")

        resolved_config = self._get_resolved_config(
            self._test_dispatch_create_config, request_options
        )

        request_body = StrategyTestDispatch(
            inputs=inputs,
            pursuit_step_key=pursuit_step_key,
            expected_preview_digest=expected_preview_digest,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "expected_draft_revision": expected_draft_revision,
                        "expected_published_version": expected_published_version,
                        "expected_initial_version": expected_initial_version,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(StrategyTestDispatch).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/automations/{{automation_id}}/test-dispatch/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header("Idempotency-Key", idempotency_key)
            .add_path("automation_id", automation_id)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(415, ApiErrorDetail)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        if status in {200, 201} and response in (b"", ""):
            return _typing_cast(
                Union[PublicTestDispatchReceipt, PublicTestDispatchReceipt], None
            )
        if status == 200:
            return _typing_cast(
                Union[PublicTestDispatchReceipt, PublicTestDispatchReceipt],
                (
                    None
                    if response in (b"", "")
                    else (
                        PublicTestDispatchReceipt.model_validate(response)
                        if should_validate_response(resolved_config)
                        else construct_lenient(PublicTestDispatchReceipt, response)
                    )
                ),
            )
        if status == 201:
            return _typing_cast(
                Union[PublicTestDispatchReceipt, PublicTestDispatchReceipt],
                (
                    None
                    if response in (b"", "")
                    else (
                        PublicTestDispatchReceipt.model_validate(response)
                        if should_validate_response(resolved_config)
                        else construct_lenient(PublicTestDispatchReceipt, response)
                    )
                ),
            )
        raise ApiError("Error on deserializing the response.", status, response)

    @cast_models
    def test_preview_create(
        self,
        automation_id: str,
        *,
        pursuit_step_key: str,
        inputs: Optional[dict] = SENTINEL,
        expected_draft_revision: Optional[int] = SENTINEL,
        expected_published_version: Optional[int] = SENTINEL,
        expected_initial_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PublicTestPreviewResult:
        """
        Use the current published version and a key from published_steps for a published test. A draft requires **Read / Run / Create**, including after an exact promotion. Use the draft revision from Get configuration. For an initial saved workflow without a shared draft or publication, also send the automation version as expected_initial_version. A replaced or discarded draft and a superseded publication return HTTP 409. Omit inputs to discover the selected fields. Supply inputs to resolve sender, recipient, email copies and content using delivery rules. A preview creates no work and contacts no provider. Review the result before submitting its digest to the test dispatch operation.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        pursuit_step_key : str
            Stable key of the selected communication.

        inputs : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Omit for the selected input fields. Supply values by input key to review the actual send. Omitted optional inputs use the saved defaults.

        expected_draft_revision : typing.Optional[int]
            Reviewed draft revision, including zero. Requires Read / Run / Create. Omit for a published test.

        expected_published_version : typing.Optional[int]
            Reviewed current publication. Omit for a draft test. A newer publication invalidates this selection.

        expected_initial_version : typing.Optional[int]
            Required only for an initial saved configuration with no shared draft or publication. Use the automation version alongside the draft revision.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicTestPreviewResult

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.automations.test_preview_create(
            automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            pursuit_step_key="pursuit_step_key",
        )
        """

        Validator(str).validate(automation_id, "automation_id")

        resolved_config = self._get_resolved_config(
            self._test_preview_create_config, request_options
        )

        request_body = StrategyTestPreview(
            pursuit_step_key=pursuit_step_key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "inputs": inputs,
                        "expected_draft_revision": expected_draft_revision,
                        "expected_published_version": expected_published_version,
                        "expected_initial_version": expected_initial_version,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(StrategyTestPreview).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/automations/{{automation_id}}/test-preview/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("automation_id", automation_id)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(415, ApiErrorDetail)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicTestPreviewResult,
            (
                None
                if response in (b"", "")
                else (
                    PublicTestPreviewResult.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicTestPreviewResult, response)
                )
            ),
        )

    @cast_models
    def setup_options_create(
        self,
        *,
        slot: RecipeSlot,
        bindings: Optional[Dict[str, str]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> List[PublicDraftSetupOption]:
        """
        Find eligible organization resources for a draft. To discover incoming analysis fields, choose a phone_number slot with channel call or chat. Use a returned field's name as parameter_key and inbound_conversation as the condition's step_key.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        slot : RecipeSlot
            A named resource selection supplied by each receiving organization.

            connection_slot links provider-owned resources to another selected slot.
            Component identity restricts event/action choices without copying credentials.

        bindings : typing.Optional[typing.Dict[str, str]]
            Map from slot names or local aliases to the chosen resource IDs or value sources.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PublicDraftSetupOption]

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.automations.setup_options_create(
            slot={
                "key": "key",
                "label": "label",
                "kind": "connection"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._setup_options_create_config, request_options
        )

        request_body = DraftSetupOptions(
            slot=slot,
            **dict[str, Any](
                {k: v for k, v in {"bindings": bindings}.items() if v is not SENTINEL}
            ),
        )
        Validator(DraftSetupOptions).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/automations/setup-options/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(415, ApiErrorDetail)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            List[PublicDraftSetupOption],
            (
                [
                    PublicDraftSetupOption.model_validate(item)
                    for item in (response if isinstance(response, list) else [])
                ]
                if should_validate_response(resolved_config)
                else construct_lenient(
                    List[PublicDraftSetupOption],
                    (response if isinstance(response, list) else []),
                )
            ),
        )

    @cast_models
    def validate_create(
        self,
        *,
        config: StrategyDraftConfigSchema,
        draft_setup: Optional[StrategyDraftSetupSchema] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> StrategyValidationResponse:
        """
        Check and normalize a proposed automation without saving it. To configure analysis from an incoming Call or Chat, use `inbound_conversation` as the step key and choose a finding from `incoming_analysis_fields` returned by setup options. Use a typed analysis finding to establish human participation or confirmation. A Call can be answered and reach voicemail. A valid result means the draft can be saved. Review warnings using their dot-separated field paths. Resolve each warning with blocks_publication set to true before publishing or enabling. Independent checks can report additional findings while setup is still pending. For configured actions, validation can read provider input fields using the saved capability settings without executing the action. Invalid mappings or unavailable provider metadata can produce advisory warnings, which do not prevent either operation. Repair structural errors using the returned field path, then review the normalized draft and obtain user approval.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        config : StrategyDraftConfigSchema
            A complete authoring definition with explicit pending resource references.

        draft_setup : typing.Optional[StrategyDraftSetupSchema]
            Setup resources and bindings that still need to be reviewed for this draft.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyValidationResponse

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.automations.validate_create(
            config={
                "schema_version": 1,
                "inputs": [
                    {
                        "key": "email",
                        "label": "Email address",
                        "type": "email"
                    },
                    {
                        "key": "phone_number",
                        "label": "Mobile number",
                        "type": "phone_number"
                    },
                    {
                        "key": "order_no",
                        "label": "Order number",
                        "type": "string"
                    },
                    {
                        "key": "sms_allowed",
                        "label": "SMS allowed",
                        "type": "boolean"
                    }
                ],
                "trigger": {
                    "type": "manual"
                },
                "pursuit": {
                    "destinations": {
                        "email_input": "email"
                    },
                    "steps": [
                        {
                            "key": "outreach",
                            "channel": "email",
                            "subject": "Order {{order_no}}",
                            "body": "Your order is ready."
                        }
                    ]
                },
                "completion": {},
                "completion_actions": [
                    {
                        "type": "flag_for_review",
                        "input_mapping": {
                            "message": {
                                "type": "template",
                                "template": "Review follow-up for {{order_no}}."
                            }
                        },
                        "key": "approve"
                    },
                    {
                        "type": "send_email",
                        "sender_id": "native:email",
                        "input_mapping": {
                            "recipient": {
                                "type": "run_input",
                                "input_key": "email"
                            },
                            "subject": {
                                "type": "template",
                                "template": "Order {{order_no}}"
                            },
                            "body": {
                                "type": "literal",
                                "value": "Your order is ready for pickup."
                            }
                        },
                        "key": "email_receipt"
                    },
                    {
                        "type": "send_sms",
                        "sender_id": "native:42",
                        "input_mapping": {
                            "recipient": {
                                "type": "run_input",
                                "input_key": "phone_number"
                            },
                            "body": {
                                "type": "template",
                                "template": "Order {{order_no}} is ready for pickup."
                            }
                        },
                        "run_when": {
                            "source": {
                                "type": "run_input",
                                "input_key": "sms_allowed"
                            },
                            "operator": "equals",
                            "value": True
                        },
                        "key": "sms_receipt"
                    },
                    {
                        "type": "run_workflow",
                        "target_strategy_id": "88347ed8-1320-44f1-8378-441fbc2ea8f7",
                        "input_mapping": {
                            "phone_number": {
                                "type": "run_input",
                                "input_key": "phone_number"
                            }
                        },
                        "key": "start_follow_up"
                    },
                    {
                        "type": "http_request",
                        "http_request": {
                            "body_format": "json"
                        },
                        "input_mapping": {
                            "method": {
                                "type": "literal",
                                "value": "POST"
                            },
                            "url": {
                                "type": "literal",
                                "value": "https://example.com/order-status"
                            },
                            "headers": {
                                "type": "literal",
                                "value": {
                                    "X-Event": "order_ready"
                                }
                            },
                            "body": {
                                "type": "json_template",
                                "template": {
                                    "order_no": "{{information.order_reference}}"
                                }
                            }
                        },
                        "bindings": {
                            "order_reference": {
                                "type": "run_input",
                                "input_key": "order_no"
                            }
                        },
                        "key": "notify_order_system"
                    },
                    {
                        "type": "capability",
                        "action_id": "74f03846-7d32-4b6d-9827-dc9d041e12c3",
                        "input_mapping": {
                            "myColumnData": {
                                "type": "list",
                                "items": [
                                    {
                                        "type": "run_input",
                                        "input_key": "order_no"
                                    },
                                    {
                                        "type": "literal",
                                        "value": "Ready"
                                    }
                                ]
                            }
                        },
                        "key": "record_row"
                    }
                ]
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._validate_create_config, request_options
        )

        request_body = StrategyValidationRequest(
            config=config,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"draft_setup": draft_setup}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(StrategyValidationRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/automations/validate/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(415, ApiErrorDetail)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            StrategyValidationResponse,
            (
                None
                if response in (b"", "")
                else (
                    StrategyValidationResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(StrategyValidationResponse, response)
                )
            ),
        )


class RawAutomationsClient:
    """
    Raw-response client for AutomationsClient.

    Each method delegates to the matching :class:`AutomationsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: AutomationsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        limit: Optional[int] = SENTINEL,
        metadata: Optional[str] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        ordering: Optional[List[AutomationsListRequestOrdering]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedPublicAutomationSummaryList]:
        data = AutomationsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "limit": limit,
                        "metadata": metadata,
                        "offset": offset,
                        "ordering": ordering,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def create(
        self,
        *,
        name: str,
        config: StrategyDraftConfigSchema,
        description: Optional[str] = SENTINEL,
        draft_setup: Optional[StrategyDraftSetupSchema] = SENTINEL,
        recipe_source: Optional[RecipeSource] = SENTINEL,
        creation_key: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicAutomationSummary]:
        data = AutomationsClient.create(
            self._client,
            name=name,
            config=config,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "description": description,
                        "draft_setup": draft_setup,
                        "recipe_source": recipe_source,
                        "creation_key": creation_key,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def retrieve(
        self, automation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicAutomationDetail]:
        data = AutomationsClient.retrieve(
            self._client, automation_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def partial_update(
        self,
        automation_id: str,
        *,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicAutomationMetadata]:
        data = AutomationsClient.partial_update(
            self._client,
            automation_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"name": name, "description": description}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def activation_preflight_retrieve(
        self,
        automation_id: str,
        *,
        expected_draft_revision: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[StrategyActivationPreflight]:
        data = AutomationsClient.activation_preflight_retrieve(
            self._client,
            automation_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "expected_draft_revision": expected_draft_revision
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def bulk_runs_create(
        self,
        automation_id: str,
        *,
        timezone: str,
        spacing: BulkRunSpacing,
        rows: List[BulkRunRow],
        automation_version: int,
        idempotency_key: str,
        group_name: Optional[str] = SENTINEL,
        metadata: Optional[dict] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Union[PublicBulkRunResult, PublicBulkRunResult]]:
        data = AutomationsClient.bulk_runs_create(
            self._client,
            automation_id,
            timezone=timezone,
            spacing=spacing,
            rows=rows,
            automation_version=automation_version,
            idempotency_key=idempotency_key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"group_name": group_name, "metadata": metadata}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def bulk_runs_validate_create(
        self,
        automation_id: str,
        *,
        timezone: str,
        spacing: BulkRunSpacing,
        rows: List[BulkRunRow],
        automation_version: int,
        group_name: Optional[str] = SENTINEL,
        metadata: Optional[dict] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicBulkRunPreview]:
        data = AutomationsClient.bulk_runs_validate_create(
            self._client,
            automation_id,
            timezone=timezone,
            spacing=spacing,
            rows=rows,
            automation_version=automation_version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"group_name": group_name, "metadata": metadata}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def configuration_retrieve(
        self, automation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[StrategyConfigurationState]:
        data = AutomationsClient.configuration_retrieve(
            self._client, automation_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def configuration_update(
        self,
        automation_id: str,
        *,
        expected_draft_revision: int,
        configuration: StrategyConfiguration,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[StrategyConfigurationState]:
        data = AutomationsClient.configuration_update(
            self._client,
            automation_id,
            expected_draft_revision=expected_draft_revision,
            configuration=configuration,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def configuration_preflight_create(
        self,
        automation_id: str,
        *,
        expected_draft_revision: int,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ConfigurationPreflight]:
        data = AutomationsClient.configuration_preflight_create(
            self._client,
            automation_id,
            expected_draft_revision=expected_draft_revision,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def configuration_publish_create(
        self,
        automation_id: str,
        *,
        expected_draft_revision: int,
        idempotency_key: str,
        activate: Optional[bool] = SENTINEL,
        dependency_versions: Optional[Dict[str, int]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[StrategyConfigurationState]:
        data = AutomationsClient.configuration_publish_create(
            self._client,
            automation_id,
            expected_draft_revision=expected_draft_revision,
            idempotency_key=idempotency_key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "activate": activate,
                        "dependency_versions": dependency_versions,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def configuration_versions_retrieve(
        self,
        automation_id: str,
        version: int,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[StrategyConfigurationVersion]:
        data = AutomationsClient.configuration_versions_retrieve(
            self._client, automation_id, version, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def disable_create(
        self, automation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicAutomationDetail]:
        data = AutomationsClient.disable_create(
            self._client, automation_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def enable_create(
        self,
        automation_id: str,
        *,
        expected_version: Optional[int] = SENTINEL,
        dependency_versions: Optional[Dict[str, int]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicAutomationDetail]:
        data = AutomationsClient.enable_create(
            self._client,
            automation_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "expected_version": expected_version,
                        "dependency_versions": dependency_versions,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def metadata_partial_update(
        self,
        automation_id: str,
        *,
        metadata: Optional[dict] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RunMetadataPatch]:
        data = AutomationsClient.metadata_partial_update(
            self._client,
            automation_id,
            **dict[str, Any](
                {k: v for k, v in {"metadata": metadata}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def runs_create(
        self,
        automation_id: str,
        *,
        inputs: dict,
        idempotency_key: str,
        metadata: Optional[dict] = SENTINEL,
        scheduled_at: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Union[PublicAutomationRunReceipt, PublicAutomationRunReceipt]]:
        data = AutomationsClient.runs_create(
            self._client,
            automation_id,
            inputs=inputs,
            idempotency_key=idempotency_key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "metadata": metadata,
                        "scheduled_at": scheduled_at,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def test_dispatch_create(
        self,
        automation_id: str,
        *,
        inputs: dict,
        pursuit_step_key: str,
        expected_preview_digest: str,
        idempotency_key: str,
        expected_draft_revision: Optional[int] = SENTINEL,
        expected_published_version: Optional[int] = SENTINEL,
        expected_initial_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Union[PublicTestDispatchReceipt, PublicTestDispatchReceipt]]:
        data = AutomationsClient.test_dispatch_create(
            self._client,
            automation_id,
            inputs=inputs,
            pursuit_step_key=pursuit_step_key,
            expected_preview_digest=expected_preview_digest,
            idempotency_key=idempotency_key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "expected_draft_revision": expected_draft_revision,
                        "expected_published_version": expected_published_version,
                        "expected_initial_version": expected_initial_version,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def test_preview_create(
        self,
        automation_id: str,
        *,
        pursuit_step_key: str,
        inputs: Optional[dict] = SENTINEL,
        expected_draft_revision: Optional[int] = SENTINEL,
        expected_published_version: Optional[int] = SENTINEL,
        expected_initial_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicTestPreviewResult]:
        data = AutomationsClient.test_preview_create(
            self._client,
            automation_id,
            pursuit_step_key=pursuit_step_key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "inputs": inputs,
                        "expected_draft_revision": expected_draft_revision,
                        "expected_published_version": expected_published_version,
                        "expected_initial_version": expected_initial_version,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def setup_options_create(
        self,
        *,
        slot: RecipeSlot,
        bindings: Optional[Dict[str, str]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[List[PublicDraftSetupOption]]:
        data = AutomationsClient.setup_options_create(
            self._client,
            slot=slot,
            **dict[str, Any](
                {k: v for k, v in {"bindings": bindings}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def validate_create(
        self,
        *,
        config: StrategyDraftConfigSchema,
        draft_setup: Optional[StrategyDraftSetupSchema] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[StrategyValidationResponse]:
        data = AutomationsClient.validate_create(
            self._client,
            config=config,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"draft_setup": draft_setup}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncAutomationsClient(AutomationsClient):
    """
    Async wrapper for AutomationsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawAutomationsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawAutomationsClient(self)

    def list(
        self,
        *,
        limit: Optional[int] = SENTINEL,
        metadata: Optional[str] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        ordering: Optional[List[AutomationsListRequestOrdering]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PaginatedPublicAutomationSummaryList]:  # type: ignore[override]
        """
        List automations and their current metadata across all lifecycle statuses in the key's organization. Each summary includes published input declarations. A null `published_version` means no publication. A numbered publication can have an empty `inputs` array. Use `metadata` to filter the results before pagination. Results are sorted by name by default. Set `ordering` to `created_at` or `updated_at` to sort by those timestamps. Prefix either field with `-` for descending order.

        Minimum key scope is **Read**.

        Parameters
        ----------
        limit : typing.Optional[int]
            Number of results to return per page.

        metadata : typing.Optional[str]
            URL-encoded JSON object for typed or nested matches. Every supplied value must be contained in saved metadata. Objects may have extra keys. Arrays may have extra elements, and element order and duplicates do not affect the match. A JSON string is distinct from a number, boolean or null. Send one metadata filter per request.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        ordering : typing.Optional[typing.Sequence[AutomationsListRequestOrdering]]
            Ordering

            * `created_at` - Created at
            * `-created_at` - Created at (descending)
            * `updated_at` - Updated at
            * `-updated_at` - Updated at (descending)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedPublicAutomationSummaryList
            Paginated automation summaries.

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.automations.list(
                limit=5,
                metadata="{\\"source\\":{\\"system\\":\\"crm\\"},\\"tags\\":[\\"follow-up\\"],\\"reviewed\\":false}",
                offset=6,
                ordering=[
                    "-created_at"
                ],
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "limit": limit,
                        "metadata": metadata,
                        "offset": offset,
                        "ordering": ordering,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def create(
        self,
        *,
        name: str,
        config: StrategyDraftConfigSchema,
        description: Optional[str] = SENTINEL,
        draft_setup: Optional[StrategyDraftSetupSchema] = SENTINEL,
        recipe_source: Optional[RecipeSource] = SENTINEL,
        creation_key: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PublicAutomationSummary]:  # type: ignore[override]
        """
        Create a draft from a JSON automation configuration. Incomplete choices and stale communication references can be saved. Validate the configuration to see which findings must be resolved before publication.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        name : str
            Organization-visible name for this Strategy blueprint.

        config : StrategyDraftConfigSchema
            A complete authoring definition with explicit pending resource references.

        description : typing.Optional[str]
            Optional explanation of the objective and intended use.

        draft_setup : typing.Optional[StrategyDraftSetupSchema]
            Setup resources and bindings that still need to be reviewed for this draft.

        recipe_source : typing.Optional[RecipeSource]
            Identify an already prepared recipe when saving a local edited workflow.

        creation_key : typing.Optional[str]
            Caller-generated UUID used to retry creation of the same draft without creating duplicates.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicAutomationSummary

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.automations.create(
                name="Send a follow-up email",
                config={
                    "schema_version": 1,
                    "inputs": [
                        {
                            "key": "email",
                            "label": "Email address",
                            "type": "email"
                        }
                    ],
                    "trigger": {
                        "type": "manual"
                    },
                    "pursuit": {
                        "destinations": {
                            "email_input": "email"
                        },
                        "steps": [
                            {
                                "key": "follow_up",
                                "channel": "email",
                                "subject": "Follow-up",
                                "body": "Thanks for your time."
                            }
                        ]
                    },
                    "completion": {}
                },
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            name=name,
            config=config,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "description": description,
                        "draft_setup": draft_setup,
                        "recipe_source": recipe_source,
                        "creation_key": creation_key,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def retrieve(
        self, automation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[PublicAutomationDetail]:  # type: ignore[override]
        """
        Read the published version and its input keys, types, required status, and any choices. Use these keys when starting a run or mapping the inputs of a Run Workflow action. When scheduled_at_input names an input, supply the future first outreach time through that input. Otherwise the run request can carry scheduled_at directly. Use published_steps with Read / Run or higher to identify one communication to test. An unpublished automation has no published input contract. Metadata reports the current workspace annotations regardless of the publication.

        Minimum key scope is **Read**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicAutomationDetail

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.automations.retrieve(
                automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().retrieve)(
            automation_id, request_options=request_options
        )

    def partial_update(
        self,
        automation_id: str,
        *,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PublicAutomationMetadata]:  # type: ignore[override]
        """
        Change the name or description of an automation. Omitted fields retain their current values. To change caller-owned JSON instead, [update automation metadata](https://app.tremi.ai/api/public/v1/#tag/automations/operation/automations_metadata_partial_update).

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        name : typing.Optional[str]
            Organization-visible name for this Strategy blueprint.

        description : typing.Optional[str]
            Optional explanation of the objective and intended use.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicAutomationMetadata

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.automations.partial_update(
                automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().partial_update)(
            automation_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"name": name, "description": description}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def activation_preflight_retrieve(
        self,
        automation_id: str,
        *,
        expected_draft_revision: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[StrategyActivationPreflight]:  # type: ignore[override]
        """
        Inspect the published version for issues that must be resolved before enabling it. Supply expected_draft_revision to review a draft candidate for publication and activation together. Advisory warnings stay separate from activation issues.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        expected_draft_revision : typing.Optional[int]
            Revision of the draft being reviewed. Use draft_revision from the last configuration read to detect intervening edits.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyActivationPreflight

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.automations.activation_preflight_retrieve(
                automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                expected_draft_revision=2,
            )


        asyncio.run(main())
        """
        return to_async(super().activation_preflight_retrieve)(
            automation_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "expected_draft_revision": expected_draft_revision
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def bulk_runs_create(
        self,
        automation_id: str,
        *,
        timezone: str,
        spacing: BulkRunSpacing,
        rows: List[BulkRunRow],
        automation_version: int,
        idempotency_key: str,
        group_name: Optional[str] = SENTINEL,
        metadata: Optional[dict] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Union[PublicBulkRunResult, PublicBulkRunResult]]:  # type: ignore[override]
        """
        Accept all selected rows together for one version of an enabled automation. [Validate the batch](https://app.tremi.ai/api/public/v1/#tag/automations/operation/automations_bulk_runs_validate_create) before submitting the reviewed version, time zone, spacing and rows. Tremi revalidates before accepting the whole batch. Use an explicit offset for local times skipped or repeated by daylight saving. Use `group_id`, when present, to [read current group progress](https://app.tremi.ai/api/public/v1/#tag/run-groups/operation/run_groups_retrieve). Top-level metadata belongs to the batch. Each row can save independent run metadata.

        Keep the same `Idempotency-Key` and batch data when retrying a submission. A newly accepted batch returns HTTP 201 with `Idempotent-Replay: false`. An exact retry returns the original group ID and row-to-run mapping with HTTP 200 and `Idempotent-Replay: true`. Reusing the idempotency key for a different batch in the same scope returns HTTP 409. The scope is specific to the automation and the organization API key's identity. Rotating the existing key's secret preserves that identity. A different API key, even for the same organization, can submit a duplicate batch.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        timezone : str
            IANA timezone used to interpret local dates and times.

        spacing : BulkRunSpacing
            One-time scheduling controls, interpreted before workflow input defaults.

        rows : typing.Sequence[BulkRunRow]
            Each row_id and each position must be unique across the batch, including unselected rows. Only selected rows can produce runs.

        automation_version : int
            Numbered, published automation configuration to execute or inspect.

        idempotency_key : str
            Stable 1–255 character key. An exact retry returns the original receipt.

        group_name : typing.Optional[str]
            Optional workflow group name; blank uses the workflow name and import time.

        metadata : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Caller-owned JSON values stored on the batch as a whole. Each row can supply its own metadata.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Union[PublicBulkRunResult, PublicBulkRunResult]
            The batch receipt includes its group ID and row-to-run mapping. A replay returns the original receipt.

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.automations.bulk_runs_create(
                automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                idempotency_key="Idempotency-Key",
                timezone="timezone",
                spacing={},
                rows=[
                    {
                        "row_id": "row_id",
                        "position": 0,
                        "inputs": {}
                    }
                ],
                automation_version=1,
            )


        asyncio.run(main())
        """
        return to_async(super().bulk_runs_create)(
            automation_id,
            timezone=timezone,
            spacing=spacing,
            rows=rows,
            automation_version=automation_version,
            idempotency_key=idempotency_key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"group_name": group_name, "metadata": metadata}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def bulk_runs_validate_create(
        self,
        automation_id: str,
        *,
        timezone: str,
        spacing: BulkRunSpacing,
        rows: List[BulkRunRow],
        automation_version: int,
        group_name: Optional[str] = SENTINEL,
        metadata: Optional[dict] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PublicBulkRunPreview]:  # type: ignore[override]
        """
        Preview selected rows and effective schedules without creating runs. Provide an IANA time zone and an explicit offset for local times skipped or repeated by a daylight saving transition. HTTP 200 can contain `valid: false`. Review the top-level and per-row errors before you [submit the same batch](https://app.tremi.ai/api/public/v1/#tag/automations/operation/automations_bulk_runs_create).

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        timezone : str
            IANA timezone used to interpret local dates and times.

        spacing : BulkRunSpacing
            One-time scheduling controls, interpreted before workflow input defaults.

        rows : typing.Sequence[BulkRunRow]
            Each row_id and each position must be unique across the batch, including unselected rows. Only selected rows can produce runs.

        automation_version : int
            Numbered, published automation configuration to execute or inspect.

        group_name : typing.Optional[str]
            Optional workflow group name; blank uses the workflow name and import time.

        metadata : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Caller-owned JSON values stored on the batch as a whole. Each row can supply its own metadata.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicBulkRunPreview

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.automations.bulk_runs_validate_create(
                automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                timezone="timezone",
                spacing={},
                rows=[
                    {
                        "row_id": "row_id",
                        "position": 0,
                        "inputs": {}
                    }
                ],
                automation_version=1,
            )


        asyncio.run(main())
        """
        return to_async(super().bulk_runs_validate_create)(
            automation_id,
            timezone=timezone,
            spacing=spacing,
            rows=rows,
            automation_version=automation_version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"group_name": group_name, "metadata": metadata}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def configuration_retrieve(
        self, automation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[StrategyConfigurationState]:  # type: ignore[override]
        """
        Read the published configuration and any saved draft. If no draft exists, `draft` is null. Copy the current `draft_revision` into `expected_draft_revision` when you save or publish an edit. Provider credentials are write-only.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyConfigurationState

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.automations.configuration_retrieve(
                automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().configuration_retrieve)(
            automation_id, request_options=request_options
        )

    def configuration_update(
        self,
        automation_id: str,
        *,
        expected_draft_revision: int,
        configuration: StrategyConfiguration,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[StrategyConfigurationState]:  # type: ignore[override]
        """
        [Read the automation configuration](https://app.tremi.ai/api/public/v1/#tag/automations/operation/automations_configuration_retrieve) and copy its `draft_revision` into `expected_draft_revision`. Submit the reviewed draft under `configuration`. The published version stays available to live runs. If HTTP 409 reports that the draft changed, read it again and review the intervening edits before saving with the new revision.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        expected_draft_revision : int
            Copy draft_revision from the configuration you reviewed. If someone saves another edit first, refresh the draft and review the changes before submitting again.

        configuration : StrategyConfiguration
            Workflow settings saved independently of the live identity.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyConfigurationState

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.automations.configuration_update(
                automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                expected_draft_revision=1,
                configuration={
                    "config": {
                        "inputs": [
                            {
                                "key": "key",
                                "label": "label",
                                "type": "string"
                            }
                        ],
                        "trigger": {},
                        "pursuit": {
                            "destinations": {},
                            "steps": [
                                {
                                    "key": "key",
                                    "body": "body"
                                }
                            ]
                        },
                        "completion": {},
                        "completion_action": {
                            "http_request": {
                                "success_codes": "200-299"
                            }
                        },
                        "completion_actions": [
                            {
                                "http_request": {
                                    "success_codes": "200-299"
                                },
                                "key": "key"
                            }
                        ]
                    },
                    "draft_setup": {
                        "input_fields": [
                            {
                                "value_type": "string",
                                "key": "key",
                                "action_key": "action_key",
                                "path": [
                                    "path"
                                ]
                            }
                        ]
                    }
                },
            )


        asyncio.run(main())
        """
        return to_async(super().configuration_update)(
            automation_id,
            expected_draft_revision=expected_draft_revision,
            configuration=configuration,
            request_options=request_options,
        )

    def configuration_preflight_create(
        self,
        automation_id: str,
        *,
        expected_draft_revision: int,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ConfigurationPreflight]:  # type: ignore[override]
        """
        Inspect the exact draft revision before publishing. Blocking warnings also appear in blockers. You can publish with advisory warnings when can_publish is true.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        expected_draft_revision : int
            Copy draft_revision from the configuration you reviewed. If someone saves another edit first, refresh the draft and review the changes before submitting again.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConfigurationPreflight

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.automations.configuration_preflight_create(
                automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                expected_draft_revision=3,
            )


        asyncio.run(main())
        """
        return to_async(super().configuration_preflight_create)(
            automation_id,
            expected_draft_revision=expected_draft_revision,
            request_options=request_options,
        )

    def configuration_publish_create(
        self,
        automation_id: str,
        *,
        expected_draft_revision: int,
        idempotency_key: str,
        activate: Optional[bool] = SENTINEL,
        dependency_versions: Optional[Dict[str, int]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[StrategyConfigurationState]:  # type: ignore[override]
        """
        Publish the reviewed draft and optionally enable the automation.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        expected_draft_revision : int
            Copy draft_revision from the configuration you reviewed. If someone saves another edit first, refresh the draft and review the changes before submitting again.

        idempotency_key : str
            Generate a UUID for this publication. If a response is lost, retry the same publication with the same UUID to retrieve its outcome. Use a new UUID for a different publication.

        activate : typing.Optional[bool]
            True enables the automation during successful publication after its activation checks pass. An already enabled automation stays enabled. False, the default, publishes while retaining the current enabled or disabled state. Failed activation leaves the previous published configuration in place.

        dependency_versions : typing.Optional[typing.Dict[str, int]]
            Optional map with configured capability UUIDs as keys and their reviewed positive integer versions as values. When supplied, cover the dependencies reported by preflight. An omitted map leaves publication to run its normal dependency and readiness checks without a caller-supplied version comparison.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyConfigurationState

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.automations.configuration_publish_create(
                automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                expected_draft_revision=2,
                idempotency_key="47efaba0-5dde-418e-956d-7a03bb715aa6",
            )


        asyncio.run(main())
        """
        return to_async(super().configuration_publish_create)(
            automation_id,
            expected_draft_revision=expected_draft_revision,
            idempotency_key=idempotency_key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "activate": activate,
                        "dependency_versions": dependency_versions,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def configuration_versions_retrieve(
        self,
        automation_id: str,
        version: int,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[StrategyConfigurationVersion]:  # type: ignore[override]
        """
        Retrieve the exact published configuration of this automation in your organization. Published versions remain available after later edits or disabling.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        version : int
            Positive integer version from this automation’s published configuration history.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyConfigurationVersion

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.automations.configuration_versions_retrieve(
                automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                version=3,
            )


        asyncio.run(main())
        """
        return to_async(super().configuration_versions_retrieve)(
            automation_id, version, request_options=request_options
        )

    def disable_create(
        self, automation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[PublicAutomationDetail]:  # type: ignore[override]
        """
        Stop the automation from accepting new runs and return its updated state. Its published configuration remains available to read.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicAutomationDetail

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.automations.disable_create(
                automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().disable_create)(
            automation_id, request_options=request_options
        )

    def enable_create(
        self,
        automation_id: str,
        *,
        expected_version: Optional[int] = SENTINEL,
        dependency_versions: Optional[Dict[str, int]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PublicAutomationDetail]:  # type: ignore[override]
        """
        Enable the reviewed published version so it can accept new runs. Resolve activation issues and confirm the expected version before submitting.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        expected_version : typing.Optional[int]
            Reviewed version to compare with the saved resource before applying the operation.

        dependency_versions : typing.Optional[typing.Dict[str, int]]
            Map each configured capability ID to its version from activation preflight. Pass the reviewed versions to detect changes before enabling the automation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicAutomationDetail

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.automations.enable_create(
                automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().enable_create)(
            automation_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "expected_version": expected_version,
                        "dependency_versions": dependency_versions,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def metadata_partial_update(
        self,
        automation_id: str,
        *,
        metadata: Optional[dict] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[RunMetadataPatch]:  # type: ignore[override]
        """
        Set caller-chosen metadata keys on this automation in any lifecycle state without changing the draft or published version. Each supplied value replaces its previous value in full. Omitted keys keep their values, and JSON null is stored as a value. Omitting metadata or sending an empty object returns the current metadata without changes.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        metadata : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Caller-chosen keys and JSON values. Each supplied value replaces its prior value.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunMetadataPatch

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.automations.metadata_partial_update(
                automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                metadata={
                    "external_system": {
                        "name": "crm"
                    },
                    "reviewed": True
                },
            )


        asyncio.run(main())
        """
        return to_async(super().metadata_partial_update)(
            automation_id,
            **dict[str, Any](
                {k: v for k, v in {"metadata": metadata}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )

    def runs_create(
        self,
        automation_id: str,
        *,
        inputs: dict,
        idempotency_key: str,
        metadata: Optional[dict] = SENTINEL,
        scheduled_at: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Union[PublicAutomationRunReceipt, PublicAutomationRunReceipt]]:  # type: ignore[override]
        """
        Start or schedule a run of an enabled automation. [Get the enabled automation](https://app.tremi.ai/api/public/v1/#tag/automations/operation/automations_retrieve) for its published input names, types and required values. Send those values in `inputs`. Optional metadata stores caller-chosen keys and JSON values for matching in later reads.

        Keep the same `Idempotency-Key`, inputs, scheduled time, and metadata when retrying a submission. A newly accepted run returns HTTP 201 with `Idempotent-Replay: false`. An exact retry returns the original run receipt with HTTP 200 and `Idempotent-Replay: true`. Reusing the idempotency key for a different run request in the same scope returns HTTP 409. The scope is specific to the automation and the organization API key's identity. Rotating the existing key's secret preserves that identity. A different API key, even for the same organization, can start a duplicate run.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        inputs : typing.Dict[str, typing.Optional[typing.Any]]
            Values keyed by automation input name. Supply the required inputs using the types shown by Get an automation.

        idempotency_key : str
            Stable retry key of 1 to 255 characters. Reuse it with the same inputs, timing, and metadata.

        metadata : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Optional caller-chosen keys and JSON values saved on this run.

        scheduled_at : typing.Optional[str]
            Future first-outreach time with an explicit timezone offset. Use the designated input instead when the workflow config selects one.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Union[PublicAutomationRunReceipt, PublicAutomationRunReceipt]
            The automation run receipt. A replay returns the original receipt.

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.automations.runs_create(
                automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                idempotency_key="Idempotency-Key",
                inputs={},
            )


        asyncio.run(main())
        """
        return to_async(super().runs_create)(
            automation_id,
            inputs=inputs,
            idempotency_key=idempotency_key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "metadata": metadata,
                        "scheduled_at": scheduled_at,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def test_dispatch_create(
        self,
        automation_id: str,
        *,
        inputs: dict,
        pursuit_step_key: str,
        expected_preview_digest: str,
        idempotency_key: str,
        expected_draft_revision: Optional[int] = SENTINEL,
        expected_published_version: Optional[int] = SENTINEL,
        expected_initial_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Union[PublicTestDispatchReceipt, PublicTestDispatchReceipt]]:  # type: ignore[override]
        """
        Use the current published version and a key from published_steps for a published test. A draft requires **Read / Run / Create**, including after an exact promotion. Use the draft revision from Get configuration. For an initial saved workflow without a shared draft or publication, also send the automation version as expected_initial_version. A replaced or discarded draft and a superseded publication return HTTP 409. Send the exact reviewed source, inputs and digest. This creates a real, immediately due provider dispatch and may incur costs. Acceptance confirms work was created. Check the run and its attempts for delivery. For an uncertain outcome, retry the identical request with the same Idempotency-Key. HTTP 201 accepts new work and HTTP 200 replays an accepted request even after an edit. Reusing the same key for a different request returns HTTP 409.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        inputs : typing.Dict[str, typing.Optional[typing.Any]]
            Values by input key from the reviewed preview. Use an empty object if all fields have defaults.

        pursuit_step_key : str
            Stable key of the selected communication.

        expected_preview_digest : str
            Digest returned by the rendered preview. Refresh the preview when values, sender or content change.

        idempotency_key : str
            Caller-scoped retry key of 1 to 255 characters. Reuse only for an identical test.

        expected_draft_revision : typing.Optional[int]
            Reviewed draft revision, including zero. Requires Read / Run / Create. Omit for a published test.

        expected_published_version : typing.Optional[int]
            Reviewed current publication. Omit for a draft test. A newer publication invalidates this selection.

        expected_initial_version : typing.Optional[int]
            Required only for an initial saved configuration with no shared draft or publication. Use the automation version alongside the draft revision.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Union[PublicTestDispatchReceipt, PublicTestDispatchReceipt]

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.automations.test_dispatch_create(
                automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                idempotency_key="Idempotency-Key",
                inputs={},
                pursuit_step_key="pursuit_step_key",
                expected_preview_digest="1966924365d7cbc668afcc4a02c0b8fafc178e0b6317d5b6f7c65b4705a597e9",
            )


        asyncio.run(main())
        """
        return to_async(super().test_dispatch_create)(
            automation_id,
            inputs=inputs,
            pursuit_step_key=pursuit_step_key,
            expected_preview_digest=expected_preview_digest,
            idempotency_key=idempotency_key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "expected_draft_revision": expected_draft_revision,
                        "expected_published_version": expected_published_version,
                        "expected_initial_version": expected_initial_version,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def test_preview_create(
        self,
        automation_id: str,
        *,
        pursuit_step_key: str,
        inputs: Optional[dict] = SENTINEL,
        expected_draft_revision: Optional[int] = SENTINEL,
        expected_published_version: Optional[int] = SENTINEL,
        expected_initial_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PublicTestPreviewResult]:  # type: ignore[override]
        """
        Use the current published version and a key from published_steps for a published test. A draft requires **Read / Run / Create**, including after an exact promotion. Use the draft revision from Get configuration. For an initial saved workflow without a shared draft or publication, also send the automation version as expected_initial_version. A replaced or discarded draft and a superseded publication return HTTP 409. Omit inputs to discover the selected fields. Supply inputs to resolve sender, recipient, email copies and content using delivery rules. A preview creates no work and contacts no provider. Review the result before submitting its digest to the test dispatch operation.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        automation_id : str
            UUID of the automation. Use the id returned when you list or create automations.

        pursuit_step_key : str
            Stable key of the selected communication.

        inputs : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Omit for the selected input fields. Supply values by input key to review the actual send. Omitted optional inputs use the saved defaults.

        expected_draft_revision : typing.Optional[int]
            Reviewed draft revision, including zero. Requires Read / Run / Create. Omit for a published test.

        expected_published_version : typing.Optional[int]
            Reviewed current publication. Omit for a draft test. A newer publication invalidates this selection.

        expected_initial_version : typing.Optional[int]
            Required only for an initial saved configuration with no shared draft or publication. Use the automation version alongside the draft revision.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicTestPreviewResult

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.automations.test_preview_create(
                automation_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                pursuit_step_key="pursuit_step_key",
            )


        asyncio.run(main())
        """
        return to_async(super().test_preview_create)(
            automation_id,
            pursuit_step_key=pursuit_step_key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "inputs": inputs,
                        "expected_draft_revision": expected_draft_revision,
                        "expected_published_version": expected_published_version,
                        "expected_initial_version": expected_initial_version,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def setup_options_create(
        self,
        *,
        slot: RecipeSlot,
        bindings: Optional[Dict[str, str]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[List[PublicDraftSetupOption]]:  # type: ignore[override]
        """
        Find eligible organization resources for a draft. To discover incoming analysis fields, choose a phone_number slot with channel call or chat. Use a returned field's name as parameter_key and inbound_conversation as the condition's step_key.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        slot : RecipeSlot
            A named resource selection supplied by each receiving organization.

            connection_slot links provider-owned resources to another selected slot.
            Component identity restricts event/action choices without copying credentials.

        bindings : typing.Optional[typing.Dict[str, str]]
            Map from slot names or local aliases to the chosen resource IDs or value sources.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PublicDraftSetupOption]

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.automations.setup_options_create(
                slot={
                    "key": "key",
                    "label": "label",
                    "kind": "connection"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().setup_options_create)(
            slot=slot,
            **dict[str, Any](
                {k: v for k, v in {"bindings": bindings}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )

    def validate_create(
        self,
        *,
        config: StrategyDraftConfigSchema,
        draft_setup: Optional[StrategyDraftSetupSchema] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[StrategyValidationResponse]:  # type: ignore[override]
        """
        Check and normalize a proposed automation without saving it. To configure analysis from an incoming Call or Chat, use `inbound_conversation` as the step key and choose a finding from `incoming_analysis_fields` returned by setup options. Use a typed analysis finding to establish human participation or confirmation. A Call can be answered and reach voicemail. A valid result means the draft can be saved. Review warnings using their dot-separated field paths. Resolve each warning with blocks_publication set to true before publishing or enabling. Independent checks can report additional findings while setup is still pending. For configured actions, validation can read provider input fields using the saved capability settings without executing the action. Invalid mappings or unavailable provider metadata can produce advisory warnings, which do not prevent either operation. Repair structural errors using the returned field path, then review the normalized draft and obtain user approval.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        config : StrategyDraftConfigSchema
            A complete authoring definition with explicit pending resource references.

        draft_setup : typing.Optional[StrategyDraftSetupSchema]
            Setup resources and bindings that still need to be reviewed for this draft.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyValidationResponse

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.automations.validate_create(
                config={
                    "schema_version": 1,
                    "inputs": [
                        {
                            "key": "email",
                            "label": "Email address",
                            "type": "email"
                        },
                        {
                            "key": "phone_number",
                            "label": "Mobile number",
                            "type": "phone_number"
                        },
                        {
                            "key": "order_no",
                            "label": "Order number",
                            "type": "string"
                        },
                        {
                            "key": "sms_allowed",
                            "label": "SMS allowed",
                            "type": "boolean"
                        }
                    ],
                    "trigger": {
                        "type": "manual"
                    },
                    "pursuit": {
                        "destinations": {
                            "email_input": "email"
                        },
                        "steps": [
                            {
                                "key": "outreach",
                                "channel": "email",
                                "subject": "Order {{order_no}}",
                                "body": "Your order is ready."
                            }
                        ]
                    },
                    "completion": {},
                    "completion_actions": [
                        {
                            "type": "flag_for_review",
                            "input_mapping": {
                                "message": {
                                    "type": "template",
                                    "template": "Review follow-up for {{order_no}}."
                                }
                            },
                            "key": "approve"
                        },
                        {
                            "type": "send_email",
                            "sender_id": "native:email",
                            "input_mapping": {
                                "recipient": {
                                    "type": "run_input",
                                    "input_key": "email"
                                },
                                "subject": {
                                    "type": "template",
                                    "template": "Order {{order_no}}"
                                },
                                "body": {
                                    "type": "literal",
                                    "value": "Your order is ready for pickup."
                                }
                            },
                            "key": "email_receipt"
                        },
                        {
                            "type": "send_sms",
                            "sender_id": "native:42",
                            "input_mapping": {
                                "recipient": {
                                    "type": "run_input",
                                    "input_key": "phone_number"
                                },
                                "body": {
                                    "type": "template",
                                    "template": "Order {{order_no}} is ready for pickup."
                                }
                            },
                            "run_when": {
                                "source": {
                                    "type": "run_input",
                                    "input_key": "sms_allowed"
                                },
                                "operator": "equals",
                                "value": True
                            },
                            "key": "sms_receipt"
                        },
                        {
                            "type": "run_workflow",
                            "target_strategy_id": "88347ed8-1320-44f1-8378-441fbc2ea8f7",
                            "input_mapping": {
                                "phone_number": {
                                    "type": "run_input",
                                    "input_key": "phone_number"
                                }
                            },
                            "key": "start_follow_up"
                        },
                        {
                            "type": "http_request",
                            "http_request": {
                                "body_format": "json"
                            },
                            "input_mapping": {
                                "method": {
                                    "type": "literal",
                                    "value": "POST"
                                },
                                "url": {
                                    "type": "literal",
                                    "value": "https://example.com/order-status"
                                },
                                "headers": {
                                    "type": "literal",
                                    "value": {
                                        "X-Event": "order_ready"
                                    }
                                },
                                "body": {
                                    "type": "json_template",
                                    "template": {
                                        "order_no": "{{information.order_reference}}"
                                    }
                                }
                            },
                            "bindings": {
                                "order_reference": {
                                    "type": "run_input",
                                    "input_key": "order_no"
                                }
                            },
                            "key": "notify_order_system"
                        },
                        {
                            "type": "capability",
                            "action_id": "74f03846-7d32-4b6d-9827-dc9d041e12c3",
                            "input_mapping": {
                                "myColumnData": {
                                    "type": "list",
                                    "items": [
                                        {
                                            "type": "run_input",
                                            "input_key": "order_no"
                                        },
                                        {
                                            "type": "literal",
                                            "value": "Ready"
                                        }
                                    ]
                                }
                            },
                            "key": "record_row"
                        }
                    ]
                },
            )


        asyncio.run(main())
        """
        return to_async(super().validate_create)(
            config=config,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"draft_setup": draft_setup}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawAutomationsClient:
    """
    Async raw-response client for AsyncAutomationsClient.
    """

    def __init__(self, client: AsyncAutomationsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        limit: Optional[int] = SENTINEL,
        metadata: Optional[str] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        ordering: Optional[List[AutomationsListRequestOrdering]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedPublicAutomationSummaryList]:
        data = await AsyncAutomationsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "limit": limit,
                        "metadata": metadata,
                        "offset": offset,
                        "ordering": ordering,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create(
        self,
        *,
        name: str,
        config: StrategyDraftConfigSchema,
        description: Optional[str] = SENTINEL,
        draft_setup: Optional[StrategyDraftSetupSchema] = SENTINEL,
        recipe_source: Optional[RecipeSource] = SENTINEL,
        creation_key: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicAutomationSummary]:
        data = await AsyncAutomationsClient.create(
            self._client,
            name=name,
            config=config,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "description": description,
                        "draft_setup": draft_setup,
                        "recipe_source": recipe_source,
                        "creation_key": creation_key,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def retrieve(
        self, automation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicAutomationDetail]:
        data = await AsyncAutomationsClient.retrieve(
            self._client, automation_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def partial_update(
        self,
        automation_id: str,
        *,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicAutomationMetadata]:
        data = await AsyncAutomationsClient.partial_update(
            self._client,
            automation_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"name": name, "description": description}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def activation_preflight_retrieve(
        self,
        automation_id: str,
        *,
        expected_draft_revision: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[StrategyActivationPreflight]:
        data = await AsyncAutomationsClient.activation_preflight_retrieve(
            self._client,
            automation_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "expected_draft_revision": expected_draft_revision
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def bulk_runs_create(
        self,
        automation_id: str,
        *,
        timezone: str,
        spacing: BulkRunSpacing,
        rows: List[BulkRunRow],
        automation_version: int,
        idempotency_key: str,
        group_name: Optional[str] = SENTINEL,
        metadata: Optional[dict] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Union[PublicBulkRunResult, PublicBulkRunResult]]:
        data = await AsyncAutomationsClient.bulk_runs_create(
            self._client,
            automation_id,
            timezone=timezone,
            spacing=spacing,
            rows=rows,
            automation_version=automation_version,
            idempotency_key=idempotency_key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"group_name": group_name, "metadata": metadata}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def bulk_runs_validate_create(
        self,
        automation_id: str,
        *,
        timezone: str,
        spacing: BulkRunSpacing,
        rows: List[BulkRunRow],
        automation_version: int,
        group_name: Optional[str] = SENTINEL,
        metadata: Optional[dict] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicBulkRunPreview]:
        data = await AsyncAutomationsClient.bulk_runs_validate_create(
            self._client,
            automation_id,
            timezone=timezone,
            spacing=spacing,
            rows=rows,
            automation_version=automation_version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"group_name": group_name, "metadata": metadata}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def configuration_retrieve(
        self, automation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[StrategyConfigurationState]:
        data = await AsyncAutomationsClient.configuration_retrieve(
            self._client, automation_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def configuration_update(
        self,
        automation_id: str,
        *,
        expected_draft_revision: int,
        configuration: StrategyConfiguration,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[StrategyConfigurationState]:
        data = await AsyncAutomationsClient.configuration_update(
            self._client,
            automation_id,
            expected_draft_revision=expected_draft_revision,
            configuration=configuration,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def configuration_preflight_create(
        self,
        automation_id: str,
        *,
        expected_draft_revision: int,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ConfigurationPreflight]:
        data = await AsyncAutomationsClient.configuration_preflight_create(
            self._client,
            automation_id,
            expected_draft_revision=expected_draft_revision,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def configuration_publish_create(
        self,
        automation_id: str,
        *,
        expected_draft_revision: int,
        idempotency_key: str,
        activate: Optional[bool] = SENTINEL,
        dependency_versions: Optional[Dict[str, int]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[StrategyConfigurationState]:
        data = await AsyncAutomationsClient.configuration_publish_create(
            self._client,
            automation_id,
            expected_draft_revision=expected_draft_revision,
            idempotency_key=idempotency_key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "activate": activate,
                        "dependency_versions": dependency_versions,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def configuration_versions_retrieve(
        self,
        automation_id: str,
        version: int,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[StrategyConfigurationVersion]:
        data = await AsyncAutomationsClient.configuration_versions_retrieve(
            self._client, automation_id, version, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def disable_create(
        self, automation_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicAutomationDetail]:
        data = await AsyncAutomationsClient.disable_create(
            self._client, automation_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def enable_create(
        self,
        automation_id: str,
        *,
        expected_version: Optional[int] = SENTINEL,
        dependency_versions: Optional[Dict[str, int]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicAutomationDetail]:
        data = await AsyncAutomationsClient.enable_create(
            self._client,
            automation_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "expected_version": expected_version,
                        "dependency_versions": dependency_versions,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def metadata_partial_update(
        self,
        automation_id: str,
        *,
        metadata: Optional[dict] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RunMetadataPatch]:
        data = await AsyncAutomationsClient.metadata_partial_update(
            self._client,
            automation_id,
            **dict[str, Any](
                {k: v for k, v in {"metadata": metadata}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def runs_create(
        self,
        automation_id: str,
        *,
        inputs: dict,
        idempotency_key: str,
        metadata: Optional[dict] = SENTINEL,
        scheduled_at: Union[str, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Union[PublicAutomationRunReceipt, PublicAutomationRunReceipt]]:
        data = await AsyncAutomationsClient.runs_create(
            self._client,
            automation_id,
            inputs=inputs,
            idempotency_key=idempotency_key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "metadata": metadata,
                        "scheduled_at": scheduled_at,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def test_dispatch_create(
        self,
        automation_id: str,
        *,
        inputs: dict,
        pursuit_step_key: str,
        expected_preview_digest: str,
        idempotency_key: str,
        expected_draft_revision: Optional[int] = SENTINEL,
        expected_published_version: Optional[int] = SENTINEL,
        expected_initial_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Union[PublicTestDispatchReceipt, PublicTestDispatchReceipt]]:
        data = await AsyncAutomationsClient.test_dispatch_create(
            self._client,
            automation_id,
            inputs=inputs,
            pursuit_step_key=pursuit_step_key,
            expected_preview_digest=expected_preview_digest,
            idempotency_key=idempotency_key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "expected_draft_revision": expected_draft_revision,
                        "expected_published_version": expected_published_version,
                        "expected_initial_version": expected_initial_version,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def test_preview_create(
        self,
        automation_id: str,
        *,
        pursuit_step_key: str,
        inputs: Optional[dict] = SENTINEL,
        expected_draft_revision: Optional[int] = SENTINEL,
        expected_published_version: Optional[int] = SENTINEL,
        expected_initial_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicTestPreviewResult]:
        data = await AsyncAutomationsClient.test_preview_create(
            self._client,
            automation_id,
            pursuit_step_key=pursuit_step_key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "inputs": inputs,
                        "expected_draft_revision": expected_draft_revision,
                        "expected_published_version": expected_published_version,
                        "expected_initial_version": expected_initial_version,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def setup_options_create(
        self,
        *,
        slot: RecipeSlot,
        bindings: Optional[Dict[str, str]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[List[PublicDraftSetupOption]]:
        data = await AsyncAutomationsClient.setup_options_create(
            self._client,
            slot=slot,
            **dict[str, Any](
                {k: v for k, v in {"bindings": bindings}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def validate_create(
        self,
        *,
        config: StrategyDraftConfigSchema,
        draft_setup: Optional[StrategyDraftSetupSchema] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[StrategyValidationResponse]:
        data = await AsyncAutomationsClient.validate_create(
            self._client,
            config=config,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"draft_setup": draft_setup}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
