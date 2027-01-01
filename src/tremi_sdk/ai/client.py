from typing import Any, Optional, cast as _typing_cast, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.prepare_operation_response import PrepareOperationResponse_adapter
from ..types.communication_design_operation_response import (
    CommunicationDesignOperationResponse_adapter,
)
from ..types.author_operation_response import AuthorOperationResponse_adapter
from ..types.analysis_operation_response import AnalysisOperationResponse_adapter
from ..types.ai_operation_recommend_not_found_response import (
    AiOperationRecommendNotFoundResponse_adapter,
)
from ..types.ai_operation_recommend_forbidden_response import (
    AiOperationRecommendForbiddenResponse_adapter,
)
from ..types.ai_operation_prepare_not_found_response import (
    AiOperationPrepareNotFoundResponse_adapter,
)
from ..types.ai_operation_prepare_forbidden_response import (
    AiOperationPrepareForbiddenResponse_adapter,
)
from ..types.ai_operation_populate_not_found_response import (
    AiOperationPopulateNotFoundResponse_adapter,
)
from ..types.ai_operation_populate_forbidden_response import (
    AiOperationPopulateForbiddenResponse_adapter,
)
from ..types.ai_operation_output_mappings_not_found_response import (
    AiOperationOutputMappingsNotFoundResponse_adapter,
)
from ..types.ai_operation_output_mappings_forbidden_response import (
    AiOperationOutputMappingsForbiddenResponse_adapter,
)
from ..types.ai_operation_match_not_found_response import (
    AiOperationMatchNotFoundResponse_adapter,
)
from ..types.ai_operation_match_forbidden_response import (
    AiOperationMatchForbiddenResponse_adapter,
)
from ..types.ai_operation_findings_not_found_response import (
    AiOperationFindingsNotFoundResponse_adapter,
)
from ..types.ai_operation_findings_forbidden_response import (
    AiOperationFindingsForbiddenResponse_adapter,
)
from ..types.ai_operation_discover_records_not_found_response import (
    AiOperationDiscoverRecordsNotFoundResponse_adapter,
)
from ..types.ai_operation_discover_records_forbidden_response import (
    AiOperationDiscoverRecordsForbiddenResponse_adapter,
)
from ..types.ai_operation_discover_not_found_response import (
    AiOperationDiscoverNotFoundResponse_adapter,
)
from ..types.ai_operation_discover_forbidden_response import (
    AiOperationDiscoverForbiddenResponse_adapter,
)
from ..types.ai_operation_communication_design_not_found_response import (
    AiOperationCommunicationDesignNotFoundResponse_adapter,
)
from ..types.ai_operation_communication_design_forbidden_response import (
    AiOperationCommunicationDesignForbiddenResponse_adapter,
)
from ..types.ai_operation_author_not_found_response import (
    AiOperationAuthorNotFoundResponse_adapter,
)
from ..types.ai_operation_author_forbidden_response import (
    AiOperationAuthorForbiddenResponse_adapter,
)
from ..types.ai_operation_analysis_not_found_response import (
    AiOperationAnalysisNotFoundResponse_adapter,
)
from ..types.ai_operation_analysis_forbidden_response import (
    AiOperationAnalysisForbiddenResponse_adapter,
)
from ..types.ai_operation_action_design_not_found_response import (
    AiOperationActionDesignNotFoundResponse_adapter,
)
from ..types.ai_operation_action_design_forbidden_response import (
    AiOperationActionDesignForbiddenResponse_adapter,
)
from ..types.ai_cancel_not_found_response import AiCancelNotFoundResponse_adapter
from ..types.ai_cancel_forbidden_response import AiCancelForbiddenResponse_adapter
from ..types.action_design_operation_response import (
    ActionDesignOperationResponse_adapter,
)
from ..types import (
    ActionDesignOperationCase,
    ActionDesignOperationRequest,
    ActionDesignOperationResponse,
    AiCancelForbiddenResponse,
    AiCancellation,
    AiCancelNotFoundResponse,
    AiFailure,
    AiOperationActionDesignForbiddenResponse,
    AiOperationActionDesignNotFoundResponse,
    AiOperationAnalysisForbiddenResponse,
    AiOperationAnalysisNotFoundResponse,
    AiOperationAuthorForbiddenResponse,
    AiOperationAuthorNotFoundResponse,
    AiOperationCommunicationDesignForbiddenResponse,
    AiOperationCommunicationDesignNotFoundResponse,
    AiOperationDiscoverForbiddenResponse,
    AiOperationDiscoverNotFoundResponse,
    AiOperationDiscoverRecordsForbiddenResponse,
    AiOperationDiscoverRecordsNotFoundResponse,
    AiOperationFindingsForbiddenResponse,
    AiOperationFindingsNotFoundResponse,
    AiOperationMatchForbiddenResponse,
    AiOperationMatchNotFoundResponse,
    AiOperationOutputMappingsForbiddenResponse,
    AiOperationOutputMappingsNotFoundResponse,
    AiOperationPopulateForbiddenResponse,
    AiOperationPopulateNotFoundResponse,
    AiOperationPrepareForbiddenResponse,
    AiOperationPrepareNotFoundResponse,
    AiOperationRecommendForbiddenResponse,
    AiOperationRecommendNotFoundResponse,
    AnalysisOperationCase,
    AnalysisOperationRequest,
    AnalysisOperationResponse,
    ApiErrorDetail,
    AuthorOperationCase,
    AuthorOperationRequest,
    AuthorOperationResponse,
    CommunicationDesignOperationCase,
    CommunicationDesignOperationRequest,
    CommunicationDesignOperationResponse,
    DiscoverOperationCase,
    DiscoverOperationRequest,
    DiscoverOperationSuccess,
    DiscoverRecordsOperationCase,
    DiscoverRecordsOperationRequest,
    DiscoverRecordsOperationSuccess,
    FindingsOperationCase,
    FindingsOperationRequest,
    FindingsOperationSuccess,
    MatchOperationCase,
    MatchOperationRequest,
    MatchOperationSuccess,
    OperationConfiguration,
    OutputMappingsOperationCase,
    OutputMappingsOperationRequest,
    OutputMappingsOperationSuccess,
    PopulateOperationCase,
    PopulateOperationRequest,
    PopulateOperationSuccess,
    PrepareOperationCase,
    PrepareOperationRequest,
    PrepareOperationResponse,
    PublicApiSuspensionError,
    RecommendOperationCase,
    RecommendOperationRequest,
    RecommendOperationSuccess,
)
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import TremiApiEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class AiClient(BaseService):
    """
    Fern-style resource client for AiClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._cancel_config: SdkConfig = {}
        self._operation_action_design_config: SdkConfig = {}
        self._operation_analysis_config: SdkConfig = {}
        self._operation_author_config: SdkConfig = {}
        self._operation_communication_design_config: SdkConfig = {}
        self._operations_configuration_config: SdkConfig = {}
        self._operation_discover_config: SdkConfig = {}
        self._operation_discover_records_config: SdkConfig = {}
        self._operation_findings_config: SdkConfig = {}
        self._operation_match_config: SdkConfig = {}
        self._operation_output_mappings_config: SdkConfig = {}
        self._operation_populate_config: SdkConfig = {}
        self._operation_prepare_config: SdkConfig = {}
        self._operation_recommend_config: SdkConfig = {}

    def set_cancel_config(self, config: SdkConfig):
        """
        Sets method-level configuration for cancel.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._cancel_config = config
        return self

    def set_operation_action_design_config(self, config: SdkConfig):
        """
        Sets method-level configuration for operation_action_design.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._operation_action_design_config = config
        return self

    def set_operation_analysis_config(self, config: SdkConfig):
        """
        Sets method-level configuration for operation_analysis.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._operation_analysis_config = config
        return self

    def set_operation_author_config(self, config: SdkConfig):
        """
        Sets method-level configuration for operation_author.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._operation_author_config = config
        return self

    def set_operation_communication_design_config(self, config: SdkConfig):
        """
        Sets method-level configuration for operation_communication_design.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._operation_communication_design_config = config
        return self

    def set_operations_configuration_config(self, config: SdkConfig):
        """
        Sets method-level configuration for operations_configuration.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._operations_configuration_config = config
        return self

    def set_operation_discover_config(self, config: SdkConfig):
        """
        Sets method-level configuration for operation_discover.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._operation_discover_config = config
        return self

    def set_operation_discover_records_config(self, config: SdkConfig):
        """
        Sets method-level configuration for operation_discover_records.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._operation_discover_records_config = config
        return self

    def set_operation_findings_config(self, config: SdkConfig):
        """
        Sets method-level configuration for operation_findings.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._operation_findings_config = config
        return self

    def set_operation_match_config(self, config: SdkConfig):
        """
        Sets method-level configuration for operation_match.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._operation_match_config = config
        return self

    def set_operation_output_mappings_config(self, config: SdkConfig):
        """
        Sets method-level configuration for operation_output_mappings.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._operation_output_mappings_config = config
        return self

    def set_operation_populate_config(self, config: SdkConfig):
        """
        Sets method-level configuration for operation_populate.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._operation_populate_config = config
        return self

    def set_operation_prepare_config(self, config: SdkConfig):
        """
        Sets method-level configuration for operation_prepare.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._operation_prepare_config = config
        return self

    def set_operation_recommend_config(self, config: SdkConfig):
        """
        Sets method-level configuration for operation_recommend.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._operation_recommend_config = config
        return self

    @property
    def with_raw_response(self) -> "RawAiClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawAiClient(self)

    @cast_models
    def cancel(
        self, request_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> AiCancellation:
        """
        Cancel the caller's own running request. An in-flight provider call may still be metered. If already finished, return its terminal outcome. Repeat safely.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        request_id : str
            Request UUID from the original operation. Use a request owned by this key or hosted user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiCancellation

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.ai.cancel(
            request_id="a5b134b0-8d75-40ce-87d6-000000000013",
        )
        """

        Validator(str).validate(request_id, "request_id")

        resolved_config = self._get_resolved_config(
            self._cancel_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/ai/{{request_id}}/cancel/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("request_id", request_id)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .serialize()
            .set_method("POST")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            AiCancellation,
            (
                None
                if response in (b"", "")
                else (
                    AiCancellation.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AiCancellation, response)
                )
            ),
        )

    @cast_models
    def operation_action_design(
        self,
        *,
        request_id: str,
        case: ActionDesignOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ActionDesignOperationResponse:
        """
        Propose one completion action for the supplied working draft or saved target. Omit action_key when adding. Refinement or replacement requires a selected action key.

        Submit the case with `trigger` set to `explicit` for a deliberate user action or `automatic` for a background action.
        Review the result before making any change. No workspace writes, deliveries or page edits occur.
        Use a new UUID for each operation, including a clarification follow-up. For transport retries
        reuse the original request ID and body. A duplicate never starts new inference. Results are
        not stored or replayed. Omit unknown evidence and optional fields. Supply only authorized
        observations. Send JSON or one gzip member using Content-Encoding: gzip. The effective deployment limit applies independently to the transmitted and decoded body (default 2 MiB, absolute maximum 4 MiB). Include at most 20 pages. Total page evidence defaults to 16,384 nodes and 1 MiB of compact UTF-8 JSON, with absolute maxima of 32,768 nodes and 2 MiB. The configuration response supplies any deployment overrides in page_capture. The server accepts either encoding within the effective limits.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        request_id : str
            Unique request ID. Reuse only for a retry of the identical request. Results are not retained.

        case : ActionDesignOperationCase
            Propose an edit to one completion action within the current draft.

        contract_version : typing.Optional[int]
            Business contract version. Omit for version two.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionDesignOperationResponse

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.ai.operation_action_design(
            request_id="a5b134b0-8d75-40ce-87d6-000000000007",
            case={
                "trigger": "explicit",
                "automation_context": {
                    "working_draft": {
                        "name": "Send a follow-up email",
                        "description": "Send a customer follow-up.",
                        "config": {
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
                        }
                    }
                },
                "user_intent": {
                    "goal": "Flag completed follow-ups for staff review.",
                    "action_kind": "flag_for_review",
                    "edit": "add"
                }
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._operation_action_design_config, request_options
        )

        request_body = ActionDesignOperationRequest(
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(ActionDesignOperationRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/ai/operations/action-design/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(413, AiFailure)
            .add_error(415, ApiErrorDetail)
            .add_error(422, AiFailure)
            .add_error(504, AiFailure)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            ActionDesignOperationResponse,
            (
                None
                if response in (b"", "")
                else (
                    ActionDesignOperationResponse_adapter.validate_python(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ActionDesignOperationResponse, response)
                )
            ),
        )

    @cast_models
    def operation_analysis(
        self,
        *,
        request_id: str,
        case: AnalysisOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> AnalysisOperationResponse:
        """
        Ask a question about one saved automation in the workspace. Omit run_ids to consider relevant authorized runs. An empty list selects no runs. Attempt-only restrictions are unsupported. The answer cites inspected runs and communication attempts.

        Submit the case with `trigger` set to `explicit` for a deliberate user action or `automatic` for a background action.
        Review the result before making any change. No workspace writes, deliveries or page edits occur.
        Use a new UUID for each operation, including a clarification follow-up. For transport retries
        reuse the original request ID and body. A duplicate never starts new inference. Results are
        not stored or replayed. Omit unknown evidence and optional fields. Supply only authorized
        observations. Send JSON or one gzip member using Content-Encoding: gzip. The effective deployment limit applies independently to the transmitted and decoded body (default 2 MiB, absolute maximum 4 MiB). Include at most 20 pages. Total page evidence defaults to 16,384 nodes and 1 MiB of compact UTF-8 JSON, with absolute maxima of 32,768 nodes and 2 MiB. The configuration response supplies any deployment overrides in page_capture. The server accepts either encoding within the effective limits.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        request_id : str
            Unique request ID. Reuse only for a retry of the identical request. Results are not retained.

        case : AnalysisOperationCase
            Investigate only authorized run evidence for one explicit question.

        contract_version : typing.Optional[int]
            Business contract version. Omit for version two.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalysisOperationResponse

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.ai.operation_analysis(
            request_id="a5b134b0-8d75-40ce-87d6-000000000008",
            case={
                "trigger": "explicit",
                "automation_context": {
                    "automation_id": "a703d384-0b82-46b3-868e-5cc179f05a17"
                },
                "user_intent": {
                    "goal": "Which follow-ups received a reply? Cite the supporting evidence."
                }
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._operation_analysis_config, request_options
        )

        request_body = AnalysisOperationRequest(
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(AnalysisOperationRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/ai/operations/analysis/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(413, AiFailure)
            .add_error(415, ApiErrorDetail)
            .add_error(422, AiFailure)
            .add_error(504, AiFailure)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            AnalysisOperationResponse,
            (
                None
                if response in (b"", "")
                else (
                    AnalysisOperationResponse_adapter.validate_python(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AnalysisOperationResponse, response)
                )
            ),
        )

    @cast_models
    def operation_author(
        self,
        *,
        request_id: str,
        case: AuthorOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> AuthorOperationResponse:
        """
        Propose a complete automation from user_intent.goal. Supply the current working_draft for refinement. For saved automations include the target automation ID, version and draft revision to detect stale work. Omit interaction_context until the user shares observations or answers.

        Submit the case with `trigger` set to `explicit` for a deliberate user action or `automatic` for a background action.
        Review the result before making any change. No workspace writes, deliveries or page edits occur.
        Use a new UUID for each operation, including a clarification follow-up. For transport retries
        reuse the original request ID and body. A duplicate never starts new inference. Results are
        not stored or replayed. Omit unknown evidence and optional fields. Supply only authorized
        observations. Send JSON or one gzip member using Content-Encoding: gzip. The effective deployment limit applies independently to the transmitted and decoded body (default 2 MiB, absolute maximum 4 MiB). Include at most 20 pages. Total page evidence defaults to 16,384 nodes and 1 MiB of compact UTF-8 JSON, with absolute maxima of 32,768 nodes and 2 MiB. The configuration response supplies any deployment overrides in page_capture. The server accepts either encoding within the effective limits.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        request_id : str
            Unique request ID. Reuse only for a retry of the identical request. Results are not retained.

        case : AuthorOperationCase
            Author a reviewable native draft or refine the current working state.

        contract_version : typing.Optional[int]
            Business contract version. Omit for version two.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthorOperationResponse

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.ai.operation_author(
            request_id="a5b134b0-8d75-40ce-87d6-000000000004",
            case={
                "trigger": "explicit",
                "user_intent": {
                    "goal": "Draft a manual email reminder using the customer’s email address and estimate number."
                }
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._operation_author_config, request_options
        )

        request_body = AuthorOperationRequest(
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(AuthorOperationRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/ai/operations/author/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(413, AiFailure)
            .add_error(415, ApiErrorDetail)
            .add_error(422, AiFailure)
            .add_error(504, AiFailure)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            AuthorOperationResponse,
            (
                None
                if response in (b"", "")
                else (
                    AuthorOperationResponse_adapter.validate_python(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AuthorOperationResponse, response)
                )
            ),
        )

    @cast_models
    def operation_communication_design(
        self,
        *,
        request_id: str,
        case: CommunicationDesignOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommunicationDesignOperationResponse:
        """
        Propose an email, SMS, call or AI chat. Add a new step without a step key. Refinement and replacement require a selected step key and a working draft or saved target. Omit edit to infer the scope from the step selection.

        Submit the case with `trigger` set to `explicit` for a deliberate user action or `automatic` for a background action.
        Review the result before making any change. No workspace writes, deliveries or page edits occur.
        Use a new UUID for each operation, including a clarification follow-up. For transport retries
        reuse the original request ID and body. A duplicate never starts new inference. Results are
        not stored or replayed. Omit unknown evidence and optional fields. Supply only authorized
        observations. Send JSON or one gzip member using Content-Encoding: gzip. The effective deployment limit applies independently to the transmitted and decoded body (default 2 MiB, absolute maximum 4 MiB). Include at most 20 pages. Total page evidence defaults to 16,384 nodes and 1 MiB of compact UTF-8 JSON, with absolute maxima of 32,768 nodes and 2 MiB. The configuration response supplies any deployment overrides in page_capture. The server accepts either encoding within the effective limits.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        request_id : str
            Unique request ID. Reuse only for a retry of the identical request. Results are not retained.

        case : CommunicationDesignOperationCase
            Review one new or revised communication.

        contract_version : typing.Optional[int]
            Business contract version. Omit for version two.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommunicationDesignOperationResponse

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.ai.operation_communication_design(
            request_id="a5b134b0-8d75-40ce-87d6-000000000005",
            case={
                "trigger": "explicit",
                "user_intent": {
                    "goal": "Draft an email requesting a delivery date.",
                    "channel": "email",
                    "edit": "add"
                }
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._operation_communication_design_config, request_options
        )

        request_body = CommunicationDesignOperationRequest(
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(CommunicationDesignOperationRequest).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/ai/operations/communication-design/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(413, AiFailure)
            .add_error(415, ApiErrorDetail)
            .add_error(422, AiFailure)
            .add_error(504, AiFailure)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            CommunicationDesignOperationResponse,
            (
                None
                if response in (b"", "")
                else (
                    CommunicationDesignOperationResponse_adapter.validate_python(
                        response
                    )
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        CommunicationDesignOperationResponse, response
                    )
                )
            ),
        )

    @cast_models
    def operations_configuration(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> OperationConfiguration:
        """
        Check support for business contract two, available operations, local features and optional deployment capture and transport limits. Omitted limits use the built-in defaults. Check the required scope separately for each operation.

        Minimum key scope is **Read**.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OperationConfiguration

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.ai.operations_configuration()
        """

        resolved_config = self._get_resolved_config(
            self._operations_configuration_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/ai/operations/configuration/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            OperationConfiguration,
            (
                None
                if response in (b"", "")
                else (
                    OperationConfiguration.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(OperationConfiguration, response)
                )
            ),
        )

    @cast_models
    def operation_discover(
        self,
        *,
        request_id: str,
        case: DiscoverOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> DiscoverOperationSuccess:
        """
        Find published automations and suggest reusable ideas. Supply a goal, page evidence or relevant facts where available. An optional automation_ids list restricts the whole eligible catalog.

        Submit the case with `trigger` set to `explicit` for a deliberate user action or `automatic` for a background action.
        Review the result before making any change. No workspace writes, deliveries or page edits occur.
        Use a new UUID for each operation, including a clarification follow-up. For transport retries
        reuse the original request ID and body. A duplicate never starts new inference. Results are
        not stored or replayed. Omit unknown evidence and optional fields. Supply only authorized
        observations. Send JSON or one gzip member using Content-Encoding: gzip. The effective deployment limit applies independently to the transmitted and decoded body (default 2 MiB, absolute maximum 4 MiB). Include at most 20 pages. Total page evidence defaults to 16,384 nodes and 1 MiB of compact UTF-8 JSON, with absolute maxima of 32,768 nodes and 2 MiB. The configuration response supplies any deployment overrides in page_capture. The server accepts either encoding within the effective limits.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        request_id : str
            Unique request ID. Reuse only for a retry of the identical request. Results are not retained.

        case : DiscoverOperationCase
            Discover from the full authorized catalog before restricting model evidence.

        contract_version : typing.Optional[int]
            Business contract version. Omit for version two.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DiscoverOperationSuccess

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.ai.operation_discover(
            request_id="a5b134b0-8d75-40ce-87d6-000000000002",
            case={
                "trigger": "explicit",
                "user_intent": {
                    "goal": "Find a published automation for sending estimate reminders."
                }
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._operation_discover_config, request_options
        )

        request_body = DiscoverOperationRequest(
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(DiscoverOperationRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/ai/operations/discover/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(413, AiFailure)
            .add_error(415, ApiErrorDetail)
            .add_error(422, AiFailure)
            .add_error(504, AiFailure)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            DiscoverOperationSuccess,
            (
                None
                if response in (b"", "")
                else (
                    DiscoverOperationSuccess.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(DiscoverOperationSuccess, response)
                )
            ),
        )

    @cast_models
    def operation_discover_records(
        self,
        *,
        request_id: str,
        case: DiscoverRecordsOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> DiscoverRecordsOperationSuccess:
        """
        Use an explicit Add from page action with a Read/Run key. Supply authorized graph observations in reading order and keep captured values local. Each returned binding joins one collection source to an exact observed node for the given record. Resolve values locally and review them before use. Missing fields have no binding. Only shareable sources are eligible for remote input matching. A successful empty result means no collections were found.

        Submit the case with `trigger` set to `explicit` for a deliberate user action or `automatic` for a background action.
        Review the result before making any change. No workspace writes, deliveries or page edits occur.
        Use a new UUID for each operation, including a clarification follow-up. For transport retries
        reuse the original request ID and body. A duplicate never starts new inference. Results are
        not stored or replayed. Omit unknown evidence and optional fields. Supply only authorized
        observations. Send JSON or one gzip member using Content-Encoding: gzip. The effective deployment limit applies independently to the transmitted and decoded body (default 2 MiB, absolute maximum 4 MiB). Include at most 20 pages. Total page evidence defaults to 16,384 nodes and 1 MiB of compact UTF-8 JSON, with absolute maxima of 32,768 nodes and 2 MiB. The configuration response supplies any deployment overrides in page_capture. The server accepts either encoding within the effective limits.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        request_id : str
            Unique request ID. Reuse only for a retry of the identical request. Results are not retained.

        case : DiscoverRecordsOperationCase
            Run discovery after the user expressly requests a read of page records.

        contract_version : typing.Optional[int]
            Business contract version. Omit for version two.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DiscoverRecordsOperationSuccess

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.ai.operation_discover_records(
            request_id="6d35ad91-ee9c-46d2-b745-2d30dd24b777",
            case={
                "trigger": "explicit",
                "page_context": {
                    "pages": [
                        {
                            "ref": "contacts",
                            "origin": "https://example.test",
                            "nodes": [
                                {
                                    "ref": "table",
                                    "kind": "table",
                                    "label": "contacts"
                                },
                                {
                                    "ref": "row-a",
                                    "parent": "table",
                                    "kind": "row"
                                },
                                {
                                    "ref": "a-name",
                                    "parent": "row-a",
                                    "kind": "cell",
                                    "label": "name",
                                    "label_ref": "label-name"
                                },
                                {
                                    "ref": "a-mobile",
                                    "parent": "row-a",
                                    "kind": "cell",
                                    "label": "mobile",
                                    "label_ref": "label-mobile"
                                },
                                {
                                    "ref": "a-email",
                                    "parent": "row-a",
                                    "kind": "cell",
                                    "label": "email",
                                    "label_ref": "label-email"
                                },
                                {
                                    "ref": "row-b",
                                    "parent": "table",
                                    "kind": "row"
                                },
                                {
                                    "ref": "b-name",
                                    "parent": "row-b",
                                    "kind": "cell",
                                    "label_ref": "label-name"
                                },
                                {
                                    "ref": "b-mobile",
                                    "parent": "row-b",
                                    "kind": "cell",
                                    "label_ref": "label-mobile"
                                }
                            ],
                            "complete": True
                        }
                    ],
                    "active_page_ref": "contacts"
                }
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._operation_discover_records_config, request_options
        )

        request_body = DiscoverRecordsOperationRequest(
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(DiscoverRecordsOperationRequest).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/ai/operations/discover-records/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(413, AiFailure)
            .add_error(415, ApiErrorDetail)
            .add_error(422, AiFailure)
            .add_error(504, AiFailure)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            DiscoverRecordsOperationSuccess,
            (
                None
                if response in (b"", "")
                else (
                    DiscoverRecordsOperationSuccess.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(DiscoverRecordsOperationSuccess, response)
                )
            ),
        )

    @cast_models
    def operation_findings(
        self,
        *,
        request_id: str,
        case: FindingsOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> FindingsOperationSuccess:
        """
        Suggest additional phone or chat findings. Include previously reviewed definitions in existing and declined keys or labels in excluded_findings. If selecting an existing step, provide the working draft or saved target that owns it.

        Submit the case with `trigger` set to `explicit` for a deliberate user action or `automatic` for a background action.
        Review the result before making any change. No workspace writes, deliveries or page edits occur.
        Use a new UUID for each operation, including a clarification follow-up. For transport retries
        reuse the original request ID and body. A duplicate never starts new inference. Results are
        not stored or replayed. Omit unknown evidence and optional fields. Supply only authorized
        observations. Send JSON or one gzip member using Content-Encoding: gzip. The effective deployment limit applies independently to the transmitted and decoded body (default 2 MiB, absolute maximum 4 MiB). Include at most 20 pages. Total page evidence defaults to 16,384 nodes and 1 MiB of compact UTF-8 JSON, with absolute maxima of 32,768 nodes and 2 MiB. The configuration response supplies any deployment overrides in page_capture. The server accepts either encoding within the effective limits.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        request_id : str
            Unique request ID. Reuse only for a retry of the identical request. Results are not retained.

        case : FindingsOperationCase
            Propose additional findings within a selected phone or chat step.

        contract_version : typing.Optional[int]
            Business contract version. Omit for version two.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FindingsOperationSuccess

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.ai.operation_findings(
            request_id="a5b134b0-8d75-40ce-87d6-000000000006",
            case={
                "trigger": "explicit",
                "user_intent": {
                    "goal": "Capture the preferred collection date when the customer confirms it.",
                    "channel": "call"
                },
                "interaction_context": {
                    "excluded_findings": [
                        "customer_phone"
                    ]
                }
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._operation_findings_config, request_options
        )

        request_body = FindingsOperationRequest(
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(FindingsOperationRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/ai/operations/findings/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(413, AiFailure)
            .add_error(415, ApiErrorDetail)
            .add_error(422, AiFailure)
            .add_error(504, AiFailure)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            FindingsOperationSuccess,
            (
                None
                if response in (b"", "")
                else (
                    FindingsOperationSuccess.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(FindingsOperationSuccess, response)
                )
            ),
        )

    @cast_models
    def operation_match(
        self,
        *,
        request_id: str,
        case: MatchOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> MatchOperationSuccess:
        """
        Supply either automation_context.fields for an unsaved form or automation_id, published_version and ordered input_keys together for a published form. Use page evidence, authorized facts or an explicit source_descriptors offer. A descriptor offer excludes supplied facts, can accompany the page that qualifies its references, and limits eligible sources even if other nodes are present. An empty offer permits no sources. Omit hints unless explicitly shared.

        Submit the case with `trigger` set to `explicit` for a deliberate user action or `automatic` for a background action.
        Review the result before making any change. No workspace writes, deliveries or page edits occur.
        Use a new UUID for each operation, including a clarification follow-up. For transport retries
        reuse the original request ID and body. A duplicate never starts new inference. Results are
        not stored or replayed. Omit unknown evidence and optional fields. Supply only authorized
        observations. Send JSON or one gzip member using Content-Encoding: gzip. The effective deployment limit applies independently to the transmitted and decoded body (default 2 MiB, absolute maximum 4 MiB). Include at most 20 pages. Total page evidence defaults to 16,384 nodes and 1 MiB of compact UTF-8 JSON, with absolute maxima of 32,768 nodes and 2 MiB. The configuration response supplies any deployment overrides in page_capture. The server accepts either encoding within the effective limits.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        request_id : str
            Unique request ID. Reuse only for a retry of the identical request. Results are not retained.

        case : MatchOperationCase
            Match selected inputs against one approved evidence scope.

        contract_version : typing.Optional[int]
            Business contract version. Omit for version two.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MatchOperationSuccess

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.ai.operation_match(
            request_id="a5b134b0-8d75-40ce-87d6-000000000003",
            case={
                "trigger": "explicit",
                "page_context": {
                    "pages": [
                        {
                            "ref": "estimate-17",
                            "origin": "https://example.test",
                            "nodes": [
                                {
                                    "ref": "approval",
                                    "kind": "text",
                                    "text": "Pending",
                                    "label": "Prior authorization"
                                }
                            ],
                            "complete": True
                        }
                    ],
                    "active_page_ref": "estimate-17"
                },
                "automation_context": {
                    "fields": [
                        {
                            "key": "approval_status",
                            "label": "Prior authorization",
                            "type": "string"
                        }
                    ]
                },
                "user_intent": {
                    "goal": "Read the prior authorization status on the active estimate."
                },
                "interaction_context": {
                    "source_descriptors": [
                        {
                            "source": {
                                "type": "field",
                                "page_ref": "estimate-17",
                                "ref": "approval"
                            },
                            "label": "Prior authorization",
                            "input_keys": [
                                "approval_status"
                            ]
                        }
                    ]
                }
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._operation_match_config, request_options
        )

        request_body = MatchOperationRequest(
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(MatchOperationRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/ai/operations/match/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(413, AiFailure)
            .add_error(415, ApiErrorDetail)
            .add_error(422, AiFailure)
            .add_error(504, AiFailure)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            MatchOperationSuccess,
            (
                None
                if response in (b"", "")
                else (
                    MatchOperationSuccess.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(MatchOperationSuccess, response)
                )
            ),
        )

    @cast_models
    def operation_output_mappings(
        self,
        *,
        request_id: str,
        case: OutputMappingsOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> OutputMappingsOperationSuccess:
        """
        Provide approved finding descriptors without result values. Where a finding key repeats, qualify each descriptor with a distinct origin. Include the active page for destination suggestions. Automatic requests reuse only confirmed associations.

        Submit the case with `trigger` set to `explicit` for a deliberate user action or `automatic` for a background action.
        Review the result before making any change. No workspace writes, deliveries or page edits occur.
        Use a new UUID for each operation, including a clarification follow-up. For transport retries
        reuse the original request ID and body. A duplicate never starts new inference. Results are
        not stored or replayed. Omit unknown evidence and optional fields. Supply only authorized
        observations. Send JSON or one gzip member using Content-Encoding: gzip. The effective deployment limit applies independently to the transmitted and decoded body (default 2 MiB, absolute maximum 4 MiB). Include at most 20 pages. Total page evidence defaults to 16,384 nodes and 1 MiB of compact UTF-8 JSON, with absolute maxima of 32,768 nodes and 2 MiB. The configuration response supplies any deployment overrides in page_capture. The server accepts either encoding within the effective limits.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        request_id : str
            Unique request ID. Reuse only for a retry of the identical request. Results are not retained.

        case : OutputMappingsOperationCase
            Suggest compatible editable targets for the exact selected findings.

        contract_version : typing.Optional[int]
            Business contract version. Omit for version two.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OutputMappingsOperationSuccess

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.ai.operation_output_mappings(
            request_id="a5b134b0-8d75-40ce-87d6-000000000010",
            case={
                "trigger": "explicit",
                "page_context": {
                    "pages": [
                        {
                            "ref": "estimate-17",
                            "origin": "https://example.test",
                            "nodes": [
                                {
                                    "ref": "notes",
                                    "kind": "control",
                                    "label": "Internal notes",
                                    "control_type": "textarea",
                                    "editable": True
                                }
                            ],
                            "complete": True
                        }
                    ],
                    "active_page_ref": "estimate-17"
                },
                "interaction_context": {
                    "findings": [
                        {
                            "key": "approval_status",
                            "label": "Prior authorization",
                            "type": "string",
                            "ref": "approval-status"
                        }
                    ]
                }
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._operation_output_mappings_config, request_options
        )

        request_body = OutputMappingsOperationRequest(
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(OutputMappingsOperationRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/ai/operations/output-mappings/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(413, AiFailure)
            .add_error(415, ApiErrorDetail)
            .add_error(422, AiFailure)
            .add_error(504, AiFailure)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            OutputMappingsOperationSuccess,
            (
                None
                if response in (b"", "")
                else (
                    OutputMappingsOperationSuccess.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(OutputMappingsOperationSuccess, response)
                )
            ),
        )

    @cast_models
    def operation_populate(
        self,
        *,
        request_id: str,
        case: PopulateOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PopulateOperationSuccess:
        """
        Supply a pinned published form or unsaved input definitions, then choose either form rows or a collection scope. Empty sources exclude all sources. Keep captured values local and send descriptors and compatibility only. An explicit user action may request a fill or a suggestion.

        Submit the case with `trigger` set to `explicit` for a deliberate user action or `automatic` for a background action.
        Review the result before making any change. No workspace writes, deliveries or page edits occur.
        Use a new UUID for each operation, including a clarification follow-up. For transport retries
        reuse the original request ID and body. A duplicate never starts new inference. Results are
        not stored or replayed. Omit unknown evidence and optional fields. Supply only authorized
        observations. Send JSON or one gzip member using Content-Encoding: gzip. The effective deployment limit applies independently to the transmitted and decoded body (default 2 MiB, absolute maximum 4 MiB). Include at most 20 pages. Total page evidence defaults to 16,384 nodes and 1 MiB of compact UTF-8 JSON, with absolute maxima of 32,768 nodes and 2 MiB. The configuration response supplies any deployment overrides in page_capture. The server accepts either encoding within the effective limits.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        request_id : str
            Unique request ID. Reuse only for a retry of the identical request. Results are not retained.

        case : PopulateOperationCase
            Remote population is read-only and does not transport browser values.

        contract_version : typing.Optional[int]
            Business contract version. Omit for version two.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PopulateOperationSuccess

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.ai.operation_populate(
            request_id="a5b134b0-8d75-40ce-87d6-000000000011",
            case={
                "trigger": "explicit",
                "page_context": {
                    "pages": [
                        {
                            "ref": "estimate-17",
                            "origin": "https://example.test",
                            "nodes": [
                                {
                                    "ref": "approval",
                                    "kind": "text",
                                    "label": "Prior authorization"
                                }
                            ],
                            "complete": True
                        }
                    ],
                    "active_page_ref": "estimate-17"
                },
                "automation_context": {
                    "fields": [
                        {
                            "key": "approval_status",
                            "label": "Prior authorization",
                            "type": "string"
                        }
                    ]
                },
                "user_intent": {
                    "population_action": "suggest"
                },
                "interaction_context": {
                    "rows": [
                        {
                            "row_ref": "estimate-form",
                            "record": {
                                "page_ref": "page_ref",
                                "ref": "ref"
                            },
                            "page_ref": "estimate-17",
                            "input_keys": [
                                "approval_status"
                            ],
                            "states": [
                                {
                                    "key": "approval_status",
                                    "state": "blank"
                                }
                            ],
                            "sources": [
                                {
                                    "type": "field",
                                    "page_ref": "estimate-17",
                                    "ref": "approval"
                                }
                            ],
                            "compatibility": [
                                {
                                    "key": "approval_status",
                                    "source": {
                                        "type": "field",
                                        "page_ref": "estimate-17",
                                        "ref": "approval"
                                    },
                                    "state": "compatible"
                                }
                            ]
                        }
                    ]
                }
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._operation_populate_config, request_options
        )

        request_body = PopulateOperationRequest(
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(PopulateOperationRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/ai/operations/populate/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(413, AiFailure)
            .add_error(415, ApiErrorDetail)
            .add_error(422, AiFailure)
            .add_error(504, AiFailure)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PopulateOperationSuccess,
            (
                None
                if response in (b"", "")
                else (
                    PopulateOperationSuccess.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PopulateOperationSuccess, response)
                )
            ),
        )

    @cast_models
    def operation_prepare(
        self,
        *,
        request_id: str,
        case: PrepareOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PrepareOperationResponse:
        """
        Prepare text using the first supplied evidence in this order: output_text, selected_text, run_id. Blank text deliberately withholds evidence and prevents fallback to a run. Omit page_context for manual placement.

        Submit the case with `trigger` set to `explicit` for a deliberate user action or `automatic` for a background action.
        Review the result before making any change. No workspace writes, deliveries or page edits occur.
        Use a new UUID for each operation, including a clarification follow-up. For transport retries
        reuse the original request ID and body. A duplicate never starts new inference. Results are
        not stored or replayed. Omit unknown evidence and optional fields. Supply only authorized
        observations. Send JSON or one gzip member using Content-Encoding: gzip. The effective deployment limit applies independently to the transmitted and decoded body (default 2 MiB, absolute maximum 4 MiB). Include at most 20 pages. Total page evidence defaults to 16,384 nodes and 1 MiB of compact UTF-8 JSON, with absolute maxima of 32,768 nodes and 2 MiB. The configuration response supplies any deployment overrides in page_capture. The server accepts either encoding within the effective limits.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        request_id : str
            Unique request ID. Reuse only for a retry of the identical request. Results are not retained.

        case : PrepareOperationCase
            Prepare reviewed text within the user-selected evidence boundary.

        contract_version : typing.Optional[int]
            Business contract version. Omit for version two.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrepareOperationResponse

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.ai.operation_prepare(
            request_id="a5b134b0-8d75-40ce-87d6-000000000009",
            case={
                "trigger": "explicit",
                "user_intent": {
                    "goal": "Draft a concise internal note for the estimate."
                },
                "interaction_context": {
                    "selected_text": "Prior authorization is pending."
                }
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._operation_prepare_config, request_options
        )

        request_body = PrepareOperationRequest(
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(PrepareOperationRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/ai/operations/prepare/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(413, AiFailure)
            .add_error(415, ApiErrorDetail)
            .add_error(422, AiFailure)
            .add_error(504, AiFailure)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PrepareOperationResponse,
            (
                None
                if response in (b"", "")
                else (
                    PrepareOperationResponse_adapter.validate_python(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PrepareOperationResponse, response)
                )
            ),
        )

    @cast_models
    def operation_recommend(
        self,
        *,
        request_id: str,
        case: RecommendOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> RecommendOperationSuccess:
        """
        Rank authorized published automations. Omit automation_context to use the full workspace catalog. An empty automation_ids list offers none. Page observations and confirmed relationships are optional.

        Submit the case with `trigger` set to `explicit` for a deliberate user action or `automatic` for a background action.
        Review the result before making any change. No workspace writes, deliveries or page edits occur.
        Use a new UUID for each operation, including a clarification follow-up. For transport retries
        reuse the original request ID and body. A duplicate never starts new inference. Results are
        not stored or replayed. Omit unknown evidence and optional fields. Supply only authorized
        observations. Send JSON or one gzip member using Content-Encoding: gzip. The effective deployment limit applies independently to the transmitted and decoded body (default 2 MiB, absolute maximum 4 MiB). Include at most 20 pages. Total page evidence defaults to 16,384 nodes and 1 MiB of compact UTF-8 JSON, with absolute maxima of 32,768 nodes and 2 MiB. The configuration response supplies any deployment overrides in page_capture. The server accepts either encoding within the effective limits.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        request_id : str
            Unique request ID. Reuse only for a retry of the identical request. Results are not retained.

        case : RecommendOperationCase
            Rank enabled published automations using page structure and confirmed relationships.

        contract_version : typing.Optional[int]
            Business contract version. Omit for version two.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RecommendOperationSuccess

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.ai.operation_recommend(
            request_id="a5b134b0-8d75-40ce-87d6-000000000001",
            case={
                "trigger": "automatic",
                "page_context": {
                    "pages": [
                        {
                            "ref": "estimate-17",
                            "origin": "https://example.test",
                            "nodes": [
                                {
                                    "ref": "heading",
                                    "kind": "heading",
                                    "text": "Open estimates"
                                }
                            ],
                            "complete": True
                        }
                    ],
                    "active_page_ref": "estimate-17"
                }
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._operation_recommend_config, request_options
        )

        request_body = RecommendOperationRequest(
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(RecommendOperationRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/ai/operations/recommend/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(413, AiFailure)
            .add_error(415, ApiErrorDetail)
            .add_error(422, AiFailure)
            .add_error(504, AiFailure)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            RecommendOperationSuccess,
            (
                None
                if response in (b"", "")
                else (
                    RecommendOperationSuccess.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(RecommendOperationSuccess, response)
                )
            ),
        )


class RawAiClient:
    """
    Raw-response client for AiClient.

    Each method delegates to the matching :class:`AiClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: AiClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def cancel(
        self, request_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[AiCancellation]:
        data = AiClient.cancel(
            self._client, request_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def operation_action_design(
        self,
        *,
        request_id: str,
        case: ActionDesignOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ActionDesignOperationResponse]:
        data = AiClient.operation_action_design(
            self._client,
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def operation_analysis(
        self,
        *,
        request_id: str,
        case: AnalysisOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AnalysisOperationResponse]:
        data = AiClient.operation_analysis(
            self._client,
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def operation_author(
        self,
        *,
        request_id: str,
        case: AuthorOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AuthorOperationResponse]:
        data = AiClient.operation_author(
            self._client,
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def operation_communication_design(
        self,
        *,
        request_id: str,
        case: CommunicationDesignOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommunicationDesignOperationResponse]:
        data = AiClient.operation_communication_design(
            self._client,
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def operations_configuration(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[OperationConfiguration]:
        data = AiClient.operations_configuration(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def operation_discover(
        self,
        *,
        request_id: str,
        case: DiscoverOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[DiscoverOperationSuccess]:
        data = AiClient.operation_discover(
            self._client,
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def operation_discover_records(
        self,
        *,
        request_id: str,
        case: DiscoverRecordsOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[DiscoverRecordsOperationSuccess]:
        data = AiClient.operation_discover_records(
            self._client,
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def operation_findings(
        self,
        *,
        request_id: str,
        case: FindingsOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[FindingsOperationSuccess]:
        data = AiClient.operation_findings(
            self._client,
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def operation_match(
        self,
        *,
        request_id: str,
        case: MatchOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[MatchOperationSuccess]:
        data = AiClient.operation_match(
            self._client,
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def operation_output_mappings(
        self,
        *,
        request_id: str,
        case: OutputMappingsOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[OutputMappingsOperationSuccess]:
        data = AiClient.operation_output_mappings(
            self._client,
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def operation_populate(
        self,
        *,
        request_id: str,
        case: PopulateOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PopulateOperationSuccess]:
        data = AiClient.operation_populate(
            self._client,
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def operation_prepare(
        self,
        *,
        request_id: str,
        case: PrepareOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PrepareOperationResponse]:
        data = AiClient.operation_prepare(
            self._client,
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def operation_recommend(
        self,
        *,
        request_id: str,
        case: RecommendOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RecommendOperationSuccess]:
        data = AiClient.operation_recommend(
            self._client,
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncAiClient(AiClient):
    """
    Async wrapper for AiClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawAiClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawAiClient(self)

    def cancel(
        self, request_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[AiCancellation]:  # type: ignore[override]
        """
        Cancel the caller's own running request. An in-flight provider call may still be metered. If already finished, return its terminal outcome. Repeat safely.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        request_id : str
            Request UUID from the original operation. Use a request owned by this key or hosted user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AiCancellation

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ai.cancel(
                request_id="a5b134b0-8d75-40ce-87d6-000000000013",
            )


        asyncio.run(main())
        """
        return to_async(super().cancel)(request_id, request_options=request_options)

    def operation_action_design(
        self,
        *,
        request_id: str,
        case: ActionDesignOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ActionDesignOperationResponse]:  # type: ignore[override]
        """
        Propose one completion action for the supplied working draft or saved target. Omit action_key when adding. Refinement or replacement requires a selected action key.

        Submit the case with `trigger` set to `explicit` for a deliberate user action or `automatic` for a background action.
        Review the result before making any change. No workspace writes, deliveries or page edits occur.
        Use a new UUID for each operation, including a clarification follow-up. For transport retries
        reuse the original request ID and body. A duplicate never starts new inference. Results are
        not stored or replayed. Omit unknown evidence and optional fields. Supply only authorized
        observations. Send JSON or one gzip member using Content-Encoding: gzip. The effective deployment limit applies independently to the transmitted and decoded body (default 2 MiB, absolute maximum 4 MiB). Include at most 20 pages. Total page evidence defaults to 16,384 nodes and 1 MiB of compact UTF-8 JSON, with absolute maxima of 32,768 nodes and 2 MiB. The configuration response supplies any deployment overrides in page_capture. The server accepts either encoding within the effective limits.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        request_id : str
            Unique request ID. Reuse only for a retry of the identical request. Results are not retained.

        case : ActionDesignOperationCase
            Propose an edit to one completion action within the current draft.

        contract_version : typing.Optional[int]
            Business contract version. Omit for version two.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionDesignOperationResponse

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ai.operation_action_design(
                request_id="a5b134b0-8d75-40ce-87d6-000000000007",
                case={
                    "trigger": "explicit",
                    "automation_context": {
                        "working_draft": {
                            "name": "Send a follow-up email",
                            "description": "Send a customer follow-up.",
                            "config": {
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
                            }
                        }
                    },
                    "user_intent": {
                        "goal": "Flag completed follow-ups for staff review.",
                        "action_kind": "flag_for_review",
                        "edit": "add"
                    }
                },
            )


        asyncio.run(main())
        """
        return to_async(super().operation_action_design)(
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def operation_analysis(
        self,
        *,
        request_id: str,
        case: AnalysisOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AnalysisOperationResponse]:  # type: ignore[override]
        """
        Ask a question about one saved automation in the workspace. Omit run_ids to consider relevant authorized runs. An empty list selects no runs. Attempt-only restrictions are unsupported. The answer cites inspected runs and communication attempts.

        Submit the case with `trigger` set to `explicit` for a deliberate user action or `automatic` for a background action.
        Review the result before making any change. No workspace writes, deliveries or page edits occur.
        Use a new UUID for each operation, including a clarification follow-up. For transport retries
        reuse the original request ID and body. A duplicate never starts new inference. Results are
        not stored or replayed. Omit unknown evidence and optional fields. Supply only authorized
        observations. Send JSON or one gzip member using Content-Encoding: gzip. The effective deployment limit applies independently to the transmitted and decoded body (default 2 MiB, absolute maximum 4 MiB). Include at most 20 pages. Total page evidence defaults to 16,384 nodes and 1 MiB of compact UTF-8 JSON, with absolute maxima of 32,768 nodes and 2 MiB. The configuration response supplies any deployment overrides in page_capture. The server accepts either encoding within the effective limits.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        request_id : str
            Unique request ID. Reuse only for a retry of the identical request. Results are not retained.

        case : AnalysisOperationCase
            Investigate only authorized run evidence for one explicit question.

        contract_version : typing.Optional[int]
            Business contract version. Omit for version two.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AnalysisOperationResponse

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ai.operation_analysis(
                request_id="a5b134b0-8d75-40ce-87d6-000000000008",
                case={
                    "trigger": "explicit",
                    "automation_context": {
                        "automation_id": "a703d384-0b82-46b3-868e-5cc179f05a17"
                    },
                    "user_intent": {
                        "goal": "Which follow-ups received a reply? Cite the supporting evidence."
                    }
                },
            )


        asyncio.run(main())
        """
        return to_async(super().operation_analysis)(
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def operation_author(
        self,
        *,
        request_id: str,
        case: AuthorOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[AuthorOperationResponse]:  # type: ignore[override]
        """
        Propose a complete automation from user_intent.goal. Supply the current working_draft for refinement. For saved automations include the target automation ID, version and draft revision to detect stale work. Omit interaction_context until the user shares observations or answers.

        Submit the case with `trigger` set to `explicit` for a deliberate user action or `automatic` for a background action.
        Review the result before making any change. No workspace writes, deliveries or page edits occur.
        Use a new UUID for each operation, including a clarification follow-up. For transport retries
        reuse the original request ID and body. A duplicate never starts new inference. Results are
        not stored or replayed. Omit unknown evidence and optional fields. Supply only authorized
        observations. Send JSON or one gzip member using Content-Encoding: gzip. The effective deployment limit applies independently to the transmitted and decoded body (default 2 MiB, absolute maximum 4 MiB). Include at most 20 pages. Total page evidence defaults to 16,384 nodes and 1 MiB of compact UTF-8 JSON, with absolute maxima of 32,768 nodes and 2 MiB. The configuration response supplies any deployment overrides in page_capture. The server accepts either encoding within the effective limits.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        request_id : str
            Unique request ID. Reuse only for a retry of the identical request. Results are not retained.

        case : AuthorOperationCase
            Author a reviewable native draft or refine the current working state.

        contract_version : typing.Optional[int]
            Business contract version. Omit for version two.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthorOperationResponse

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ai.operation_author(
                request_id="a5b134b0-8d75-40ce-87d6-000000000004",
                case={
                    "trigger": "explicit",
                    "user_intent": {
                        "goal": "Draft a manual email reminder using the customer’s email address and estimate number."
                    }
                },
            )


        asyncio.run(main())
        """
        return to_async(super().operation_author)(
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def operation_communication_design(
        self,
        *,
        request_id: str,
        case: CommunicationDesignOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommunicationDesignOperationResponse]:  # type: ignore[override]
        """
        Propose an email, SMS, call or AI chat. Add a new step without a step key. Refinement and replacement require a selected step key and a working draft or saved target. Omit edit to infer the scope from the step selection.

        Submit the case with `trigger` set to `explicit` for a deliberate user action or `automatic` for a background action.
        Review the result before making any change. No workspace writes, deliveries or page edits occur.
        Use a new UUID for each operation, including a clarification follow-up. For transport retries
        reuse the original request ID and body. A duplicate never starts new inference. Results are
        not stored or replayed. Omit unknown evidence and optional fields. Supply only authorized
        observations. Send JSON or one gzip member using Content-Encoding: gzip. The effective deployment limit applies independently to the transmitted and decoded body (default 2 MiB, absolute maximum 4 MiB). Include at most 20 pages. Total page evidence defaults to 16,384 nodes and 1 MiB of compact UTF-8 JSON, with absolute maxima of 32,768 nodes and 2 MiB. The configuration response supplies any deployment overrides in page_capture. The server accepts either encoding within the effective limits.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        request_id : str
            Unique request ID. Reuse only for a retry of the identical request. Results are not retained.

        case : CommunicationDesignOperationCase
            Review one new or revised communication.

        contract_version : typing.Optional[int]
            Business contract version. Omit for version two.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommunicationDesignOperationResponse

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ai.operation_communication_design(
                request_id="a5b134b0-8d75-40ce-87d6-000000000005",
                case={
                    "trigger": "explicit",
                    "user_intent": {
                        "goal": "Draft an email requesting a delivery date.",
                        "channel": "email",
                        "edit": "add"
                    }
                },
            )


        asyncio.run(main())
        """
        return to_async(super().operation_communication_design)(
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def operations_configuration(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[OperationConfiguration]:  # type: ignore[override]
        """
        Check support for business contract two, available operations, local features and optional deployment capture and transport limits. Omitted limits use the built-in defaults. Check the required scope separately for each operation.

        Minimum key scope is **Read**.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OperationConfiguration

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ai.operations_configuration()


        asyncio.run(main())
        """
        return to_async(super().operations_configuration)(
            request_options=request_options
        )

    def operation_discover(
        self,
        *,
        request_id: str,
        case: DiscoverOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[DiscoverOperationSuccess]:  # type: ignore[override]
        """
        Find published automations and suggest reusable ideas. Supply a goal, page evidence or relevant facts where available. An optional automation_ids list restricts the whole eligible catalog.

        Submit the case with `trigger` set to `explicit` for a deliberate user action or `automatic` for a background action.
        Review the result before making any change. No workspace writes, deliveries or page edits occur.
        Use a new UUID for each operation, including a clarification follow-up. For transport retries
        reuse the original request ID and body. A duplicate never starts new inference. Results are
        not stored or replayed. Omit unknown evidence and optional fields. Supply only authorized
        observations. Send JSON or one gzip member using Content-Encoding: gzip. The effective deployment limit applies independently to the transmitted and decoded body (default 2 MiB, absolute maximum 4 MiB). Include at most 20 pages. Total page evidence defaults to 16,384 nodes and 1 MiB of compact UTF-8 JSON, with absolute maxima of 32,768 nodes and 2 MiB. The configuration response supplies any deployment overrides in page_capture. The server accepts either encoding within the effective limits.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        request_id : str
            Unique request ID. Reuse only for a retry of the identical request. Results are not retained.

        case : DiscoverOperationCase
            Discover from the full authorized catalog before restricting model evidence.

        contract_version : typing.Optional[int]
            Business contract version. Omit for version two.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DiscoverOperationSuccess

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ai.operation_discover(
                request_id="a5b134b0-8d75-40ce-87d6-000000000002",
                case={
                    "trigger": "explicit",
                    "user_intent": {
                        "goal": "Find a published automation for sending estimate reminders."
                    }
                },
            )


        asyncio.run(main())
        """
        return to_async(super().operation_discover)(
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def operation_discover_records(
        self,
        *,
        request_id: str,
        case: DiscoverRecordsOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[DiscoverRecordsOperationSuccess]:  # type: ignore[override]
        """
        Use an explicit Add from page action with a Read/Run key. Supply authorized graph observations in reading order and keep captured values local. Each returned binding joins one collection source to an exact observed node for the given record. Resolve values locally and review them before use. Missing fields have no binding. Only shareable sources are eligible for remote input matching. A successful empty result means no collections were found.

        Submit the case with `trigger` set to `explicit` for a deliberate user action or `automatic` for a background action.
        Review the result before making any change. No workspace writes, deliveries or page edits occur.
        Use a new UUID for each operation, including a clarification follow-up. For transport retries
        reuse the original request ID and body. A duplicate never starts new inference. Results are
        not stored or replayed. Omit unknown evidence and optional fields. Supply only authorized
        observations. Send JSON or one gzip member using Content-Encoding: gzip. The effective deployment limit applies independently to the transmitted and decoded body (default 2 MiB, absolute maximum 4 MiB). Include at most 20 pages. Total page evidence defaults to 16,384 nodes and 1 MiB of compact UTF-8 JSON, with absolute maxima of 32,768 nodes and 2 MiB. The configuration response supplies any deployment overrides in page_capture. The server accepts either encoding within the effective limits.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        request_id : str
            Unique request ID. Reuse only for a retry of the identical request. Results are not retained.

        case : DiscoverRecordsOperationCase
            Run discovery after the user expressly requests a read of page records.

        contract_version : typing.Optional[int]
            Business contract version. Omit for version two.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DiscoverRecordsOperationSuccess

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ai.operation_discover_records(
                request_id="6d35ad91-ee9c-46d2-b745-2d30dd24b777",
                case={
                    "trigger": "explicit",
                    "page_context": {
                        "pages": [
                            {
                                "ref": "contacts",
                                "origin": "https://example.test",
                                "nodes": [
                                    {
                                        "ref": "table",
                                        "kind": "table",
                                        "label": "contacts"
                                    },
                                    {
                                        "ref": "row-a",
                                        "parent": "table",
                                        "kind": "row"
                                    },
                                    {
                                        "ref": "a-name",
                                        "parent": "row-a",
                                        "kind": "cell",
                                        "label": "name",
                                        "label_ref": "label-name"
                                    },
                                    {
                                        "ref": "a-mobile",
                                        "parent": "row-a",
                                        "kind": "cell",
                                        "label": "mobile",
                                        "label_ref": "label-mobile"
                                    },
                                    {
                                        "ref": "a-email",
                                        "parent": "row-a",
                                        "kind": "cell",
                                        "label": "email",
                                        "label_ref": "label-email"
                                    },
                                    {
                                        "ref": "row-b",
                                        "parent": "table",
                                        "kind": "row"
                                    },
                                    {
                                        "ref": "b-name",
                                        "parent": "row-b",
                                        "kind": "cell",
                                        "label_ref": "label-name"
                                    },
                                    {
                                        "ref": "b-mobile",
                                        "parent": "row-b",
                                        "kind": "cell",
                                        "label_ref": "label-mobile"
                                    }
                                ],
                                "complete": True
                            }
                        ],
                        "active_page_ref": "contacts"
                    }
                },
            )


        asyncio.run(main())
        """
        return to_async(super().operation_discover_records)(
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def operation_findings(
        self,
        *,
        request_id: str,
        case: FindingsOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[FindingsOperationSuccess]:  # type: ignore[override]
        """
        Suggest additional phone or chat findings. Include previously reviewed definitions in existing and declined keys or labels in excluded_findings. If selecting an existing step, provide the working draft or saved target that owns it.

        Submit the case with `trigger` set to `explicit` for a deliberate user action or `automatic` for a background action.
        Review the result before making any change. No workspace writes, deliveries or page edits occur.
        Use a new UUID for each operation, including a clarification follow-up. For transport retries
        reuse the original request ID and body. A duplicate never starts new inference. Results are
        not stored or replayed. Omit unknown evidence and optional fields. Supply only authorized
        observations. Send JSON or one gzip member using Content-Encoding: gzip. The effective deployment limit applies independently to the transmitted and decoded body (default 2 MiB, absolute maximum 4 MiB). Include at most 20 pages. Total page evidence defaults to 16,384 nodes and 1 MiB of compact UTF-8 JSON, with absolute maxima of 32,768 nodes and 2 MiB. The configuration response supplies any deployment overrides in page_capture. The server accepts either encoding within the effective limits.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        request_id : str
            Unique request ID. Reuse only for a retry of the identical request. Results are not retained.

        case : FindingsOperationCase
            Propose additional findings within a selected phone or chat step.

        contract_version : typing.Optional[int]
            Business contract version. Omit for version two.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FindingsOperationSuccess

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ai.operation_findings(
                request_id="a5b134b0-8d75-40ce-87d6-000000000006",
                case={
                    "trigger": "explicit",
                    "user_intent": {
                        "goal": "Capture the preferred collection date when the customer confirms it.",
                        "channel": "call"
                    },
                    "interaction_context": {
                        "excluded_findings": [
                            "customer_phone"
                        ]
                    }
                },
            )


        asyncio.run(main())
        """
        return to_async(super().operation_findings)(
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def operation_match(
        self,
        *,
        request_id: str,
        case: MatchOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[MatchOperationSuccess]:  # type: ignore[override]
        """
        Supply either automation_context.fields for an unsaved form or automation_id, published_version and ordered input_keys together for a published form. Use page evidence, authorized facts or an explicit source_descriptors offer. A descriptor offer excludes supplied facts, can accompany the page that qualifies its references, and limits eligible sources even if other nodes are present. An empty offer permits no sources. Omit hints unless explicitly shared.

        Submit the case with `trigger` set to `explicit` for a deliberate user action or `automatic` for a background action.
        Review the result before making any change. No workspace writes, deliveries or page edits occur.
        Use a new UUID for each operation, including a clarification follow-up. For transport retries
        reuse the original request ID and body. A duplicate never starts new inference. Results are
        not stored or replayed. Omit unknown evidence and optional fields. Supply only authorized
        observations. Send JSON or one gzip member using Content-Encoding: gzip. The effective deployment limit applies independently to the transmitted and decoded body (default 2 MiB, absolute maximum 4 MiB). Include at most 20 pages. Total page evidence defaults to 16,384 nodes and 1 MiB of compact UTF-8 JSON, with absolute maxima of 32,768 nodes and 2 MiB. The configuration response supplies any deployment overrides in page_capture. The server accepts either encoding within the effective limits.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        request_id : str
            Unique request ID. Reuse only for a retry of the identical request. Results are not retained.

        case : MatchOperationCase
            Match selected inputs against one approved evidence scope.

        contract_version : typing.Optional[int]
            Business contract version. Omit for version two.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MatchOperationSuccess

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ai.operation_match(
                request_id="a5b134b0-8d75-40ce-87d6-000000000003",
                case={
                    "trigger": "explicit",
                    "page_context": {
                        "pages": [
                            {
                                "ref": "estimate-17",
                                "origin": "https://example.test",
                                "nodes": [
                                    {
                                        "ref": "approval",
                                        "kind": "text",
                                        "text": "Pending",
                                        "label": "Prior authorization"
                                    }
                                ],
                                "complete": True
                            }
                        ],
                        "active_page_ref": "estimate-17"
                    },
                    "automation_context": {
                        "fields": [
                            {
                                "key": "approval_status",
                                "label": "Prior authorization",
                                "type": "string"
                            }
                        ]
                    },
                    "user_intent": {
                        "goal": "Read the prior authorization status on the active estimate."
                    },
                    "interaction_context": {
                        "source_descriptors": [
                            {
                                "source": {
                                    "type": "field",
                                    "page_ref": "estimate-17",
                                    "ref": "approval"
                                },
                                "label": "Prior authorization",
                                "input_keys": [
                                    "approval_status"
                                ]
                            }
                        ]
                    }
                },
            )


        asyncio.run(main())
        """
        return to_async(super().operation_match)(
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def operation_output_mappings(
        self,
        *,
        request_id: str,
        case: OutputMappingsOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[OutputMappingsOperationSuccess]:  # type: ignore[override]
        """
        Provide approved finding descriptors without result values. Where a finding key repeats, qualify each descriptor with a distinct origin. Include the active page for destination suggestions. Automatic requests reuse only confirmed associations.

        Submit the case with `trigger` set to `explicit` for a deliberate user action or `automatic` for a background action.
        Review the result before making any change. No workspace writes, deliveries or page edits occur.
        Use a new UUID for each operation, including a clarification follow-up. For transport retries
        reuse the original request ID and body. A duplicate never starts new inference. Results are
        not stored or replayed. Omit unknown evidence and optional fields. Supply only authorized
        observations. Send JSON or one gzip member using Content-Encoding: gzip. The effective deployment limit applies independently to the transmitted and decoded body (default 2 MiB, absolute maximum 4 MiB). Include at most 20 pages. Total page evidence defaults to 16,384 nodes and 1 MiB of compact UTF-8 JSON, with absolute maxima of 32,768 nodes and 2 MiB. The configuration response supplies any deployment overrides in page_capture. The server accepts either encoding within the effective limits.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        request_id : str
            Unique request ID. Reuse only for a retry of the identical request. Results are not retained.

        case : OutputMappingsOperationCase
            Suggest compatible editable targets for the exact selected findings.

        contract_version : typing.Optional[int]
            Business contract version. Omit for version two.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OutputMappingsOperationSuccess

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ai.operation_output_mappings(
                request_id="a5b134b0-8d75-40ce-87d6-000000000010",
                case={
                    "trigger": "explicit",
                    "page_context": {
                        "pages": [
                            {
                                "ref": "estimate-17",
                                "origin": "https://example.test",
                                "nodes": [
                                    {
                                        "ref": "notes",
                                        "kind": "control",
                                        "label": "Internal notes",
                                        "control_type": "textarea",
                                        "editable": True
                                    }
                                ],
                                "complete": True
                            }
                        ],
                        "active_page_ref": "estimate-17"
                    },
                    "interaction_context": {
                        "findings": [
                            {
                                "key": "approval_status",
                                "label": "Prior authorization",
                                "type": "string",
                                "ref": "approval-status"
                            }
                        ]
                    }
                },
            )


        asyncio.run(main())
        """
        return to_async(super().operation_output_mappings)(
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def operation_populate(
        self,
        *,
        request_id: str,
        case: PopulateOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PopulateOperationSuccess]:  # type: ignore[override]
        """
        Supply a pinned published form or unsaved input definitions, then choose either form rows or a collection scope. Empty sources exclude all sources. Keep captured values local and send descriptors and compatibility only. An explicit user action may request a fill or a suggestion.

        Submit the case with `trigger` set to `explicit` for a deliberate user action or `automatic` for a background action.
        Review the result before making any change. No workspace writes, deliveries or page edits occur.
        Use a new UUID for each operation, including a clarification follow-up. For transport retries
        reuse the original request ID and body. A duplicate never starts new inference. Results are
        not stored or replayed. Omit unknown evidence and optional fields. Supply only authorized
        observations. Send JSON or one gzip member using Content-Encoding: gzip. The effective deployment limit applies independently to the transmitted and decoded body (default 2 MiB, absolute maximum 4 MiB). Include at most 20 pages. Total page evidence defaults to 16,384 nodes and 1 MiB of compact UTF-8 JSON, with absolute maxima of 32,768 nodes and 2 MiB. The configuration response supplies any deployment overrides in page_capture. The server accepts either encoding within the effective limits.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        request_id : str
            Unique request ID. Reuse only for a retry of the identical request. Results are not retained.

        case : PopulateOperationCase
            Remote population is read-only and does not transport browser values.

        contract_version : typing.Optional[int]
            Business contract version. Omit for version two.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PopulateOperationSuccess

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ai.operation_populate(
                request_id="a5b134b0-8d75-40ce-87d6-000000000011",
                case={
                    "trigger": "explicit",
                    "page_context": {
                        "pages": [
                            {
                                "ref": "estimate-17",
                                "origin": "https://example.test",
                                "nodes": [
                                    {
                                        "ref": "approval",
                                        "kind": "text",
                                        "label": "Prior authorization"
                                    }
                                ],
                                "complete": True
                            }
                        ],
                        "active_page_ref": "estimate-17"
                    },
                    "automation_context": {
                        "fields": [
                            {
                                "key": "approval_status",
                                "label": "Prior authorization",
                                "type": "string"
                            }
                        ]
                    },
                    "user_intent": {
                        "population_action": "suggest"
                    },
                    "interaction_context": {
                        "rows": [
                            {
                                "row_ref": "estimate-form",
                                "record": {
                                    "page_ref": "page_ref",
                                    "ref": "ref"
                                },
                                "page_ref": "estimate-17",
                                "input_keys": [
                                    "approval_status"
                                ],
                                "states": [
                                    {
                                        "key": "approval_status",
                                        "state": "blank"
                                    }
                                ],
                                "sources": [
                                    {
                                        "type": "field",
                                        "page_ref": "estimate-17",
                                        "ref": "approval"
                                    }
                                ],
                                "compatibility": [
                                    {
                                        "key": "approval_status",
                                        "source": {
                                            "type": "field",
                                            "page_ref": "estimate-17",
                                            "ref": "approval"
                                        },
                                        "state": "compatible"
                                    }
                                ]
                            }
                        ]
                    }
                },
            )


        asyncio.run(main())
        """
        return to_async(super().operation_populate)(
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def operation_prepare(
        self,
        *,
        request_id: str,
        case: PrepareOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PrepareOperationResponse]:  # type: ignore[override]
        """
        Prepare text using the first supplied evidence in this order: output_text, selected_text, run_id. Blank text deliberately withholds evidence and prevents fallback to a run. Omit page_context for manual placement.

        Submit the case with `trigger` set to `explicit` for a deliberate user action or `automatic` for a background action.
        Review the result before making any change. No workspace writes, deliveries or page edits occur.
        Use a new UUID for each operation, including a clarification follow-up. For transport retries
        reuse the original request ID and body. A duplicate never starts new inference. Results are
        not stored or replayed. Omit unknown evidence and optional fields. Supply only authorized
        observations. Send JSON or one gzip member using Content-Encoding: gzip. The effective deployment limit applies independently to the transmitted and decoded body (default 2 MiB, absolute maximum 4 MiB). Include at most 20 pages. Total page evidence defaults to 16,384 nodes and 1 MiB of compact UTF-8 JSON, with absolute maxima of 32,768 nodes and 2 MiB. The configuration response supplies any deployment overrides in page_capture. The server accepts either encoding within the effective limits.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        request_id : str
            Unique request ID. Reuse only for a retry of the identical request. Results are not retained.

        case : PrepareOperationCase
            Prepare reviewed text within the user-selected evidence boundary.

        contract_version : typing.Optional[int]
            Business contract version. Omit for version two.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrepareOperationResponse

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ai.operation_prepare(
                request_id="a5b134b0-8d75-40ce-87d6-000000000009",
                case={
                    "trigger": "explicit",
                    "user_intent": {
                        "goal": "Draft a concise internal note for the estimate."
                    },
                    "interaction_context": {
                        "selected_text": "Prior authorization is pending."
                    }
                },
            )


        asyncio.run(main())
        """
        return to_async(super().operation_prepare)(
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def operation_recommend(
        self,
        *,
        request_id: str,
        case: RecommendOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[RecommendOperationSuccess]:  # type: ignore[override]
        """
        Rank authorized published automations. Omit automation_context to use the full workspace catalog. An empty automation_ids list offers none. Page observations and confirmed relationships are optional.

        Submit the case with `trigger` set to `explicit` for a deliberate user action or `automatic` for a background action.
        Review the result before making any change. No workspace writes, deliveries or page edits occur.
        Use a new UUID for each operation, including a clarification follow-up. For transport retries
        reuse the original request ID and body. A duplicate never starts new inference. Results are
        not stored or replayed. Omit unknown evidence and optional fields. Supply only authorized
        observations. Send JSON or one gzip member using Content-Encoding: gzip. The effective deployment limit applies independently to the transmitted and decoded body (default 2 MiB, absolute maximum 4 MiB). Include at most 20 pages. Total page evidence defaults to 16,384 nodes and 1 MiB of compact UTF-8 JSON, with absolute maxima of 32,768 nodes and 2 MiB. The configuration response supplies any deployment overrides in page_capture. The server accepts either encoding within the effective limits.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        request_id : str
            Unique request ID. Reuse only for a retry of the identical request. Results are not retained.

        case : RecommendOperationCase
            Rank enabled published automations using page structure and confirmed relationships.

        contract_version : typing.Optional[int]
            Business contract version. Omit for version two.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RecommendOperationSuccess

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.ai.operation_recommend(
                request_id="a5b134b0-8d75-40ce-87d6-000000000001",
                case={
                    "trigger": "automatic",
                    "page_context": {
                        "pages": [
                            {
                                "ref": "estimate-17",
                                "origin": "https://example.test",
                                "nodes": [
                                    {
                                        "ref": "heading",
                                        "kind": "heading",
                                        "text": "Open estimates"
                                    }
                                ],
                                "complete": True
                            }
                        ],
                        "active_page_ref": "estimate-17"
                    }
                },
            )


        asyncio.run(main())
        """
        return to_async(super().operation_recommend)(
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawAiClient:
    """
    Async raw-response client for AsyncAiClient.
    """

    def __init__(self, client: AsyncAiClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def cancel(
        self, request_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[AiCancellation]:
        data = await AsyncAiClient.cancel(
            self._client, request_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def operation_action_design(
        self,
        *,
        request_id: str,
        case: ActionDesignOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ActionDesignOperationResponse]:
        data = await AsyncAiClient.operation_action_design(
            self._client,
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def operation_analysis(
        self,
        *,
        request_id: str,
        case: AnalysisOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AnalysisOperationResponse]:
        data = await AsyncAiClient.operation_analysis(
            self._client,
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def operation_author(
        self,
        *,
        request_id: str,
        case: AuthorOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[AuthorOperationResponse]:
        data = await AsyncAiClient.operation_author(
            self._client,
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def operation_communication_design(
        self,
        *,
        request_id: str,
        case: CommunicationDesignOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommunicationDesignOperationResponse]:
        data = await AsyncAiClient.operation_communication_design(
            self._client,
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def operations_configuration(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[OperationConfiguration]:
        data = await AsyncAiClient.operations_configuration(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def operation_discover(
        self,
        *,
        request_id: str,
        case: DiscoverOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[DiscoverOperationSuccess]:
        data = await AsyncAiClient.operation_discover(
            self._client,
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def operation_discover_records(
        self,
        *,
        request_id: str,
        case: DiscoverRecordsOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[DiscoverRecordsOperationSuccess]:
        data = await AsyncAiClient.operation_discover_records(
            self._client,
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def operation_findings(
        self,
        *,
        request_id: str,
        case: FindingsOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[FindingsOperationSuccess]:
        data = await AsyncAiClient.operation_findings(
            self._client,
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def operation_match(
        self,
        *,
        request_id: str,
        case: MatchOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[MatchOperationSuccess]:
        data = await AsyncAiClient.operation_match(
            self._client,
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def operation_output_mappings(
        self,
        *,
        request_id: str,
        case: OutputMappingsOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[OutputMappingsOperationSuccess]:
        data = await AsyncAiClient.operation_output_mappings(
            self._client,
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def operation_populate(
        self,
        *,
        request_id: str,
        case: PopulateOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PopulateOperationSuccess]:
        data = await AsyncAiClient.operation_populate(
            self._client,
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def operation_prepare(
        self,
        *,
        request_id: str,
        case: PrepareOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PrepareOperationResponse]:
        data = await AsyncAiClient.operation_prepare(
            self._client,
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def operation_recommend(
        self,
        *,
        request_id: str,
        case: RecommendOperationCase,
        contract_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RecommendOperationSuccess]:
        data = await AsyncAiClient.operation_recommend(
            self._client,
            request_id=request_id,
            case=case,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"contract_version": contract_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
