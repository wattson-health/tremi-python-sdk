from typing import Any, Optional, cast as _typing_cast, List, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.runs_resume_review_create_forbidden_response import (
    RunsResumeReviewCreateForbiddenResponse_adapter,
)
from ..types.runs_resume_review_create_bad_request_response import (
    RunsResumeReviewCreateBadRequestResponse_adapter,
)
from ..types.runs_metadata_partial_update_forbidden_response import (
    RunsMetadataPartialUpdateForbiddenResponse_adapter,
)
from ..types.runs_metadata_partial_update_bad_request_response import (
    RunsMetadataPartialUpdateBadRequestResponse_adapter,
)
from ..types.runs_list_bad_request_response import RunsListBadRequestResponse_adapter
from ..types.runs_dispatches_cancel_create_forbidden_response import (
    RunsDispatchesCancelCreateForbiddenResponse_adapter,
)
from ..types.runs_cancel_create_forbidden_response import (
    RunsCancelCreateForbiddenResponse_adapter,
)
from ..types.runs_analysis_partial_update_forbidden_response import (
    RunsAnalysisPartialUpdateForbiddenResponse_adapter,
)
from ..types.runs_analysis_partial_update_bad_request_response import (
    RunsAnalysisPartialUpdateBadRequestResponse_adapter,
)
from ..types.runs_acknowledge_create_forbidden_response import (
    RunsAcknowledgeCreateForbiddenResponse_adapter,
)
from ..types.runs_acknowledge_create_bad_request_response import (
    RunsAcknowledgeCreateBadRequestResponse_adapter,
)
from ..types import (
    ApiErrorDetail,
    PaginatedPublicActionExecutionList,
    PaginatedPublicAutomationRunList,
    PaginatedPublicRunDispatchList,
    PatchedRunMetadataPatch,
    PatchedStrategyAnalysisCorrection,
    PublicApiSuspensionError,
    PublicAutomationRun,
    PublicDispatchCancellation,
    RunMetadataPatch,
    RunsAcknowledgeCreateBadRequestResponse,
    RunsAcknowledgeCreateForbiddenResponse,
    RunsAnalysisPartialUpdateBadRequestResponse,
    RunsAnalysisPartialUpdateForbiddenResponse,
    RunsCancelCreateForbiddenResponse,
    RunsDispatchesCancelCreateForbiddenResponse,
    RunsListBadRequestResponse,
    RunsListRequestOrdering,
    RunsListRequestStatus,
    RunsMetadataPartialUpdateBadRequestResponse,
    RunsMetadataPartialUpdateForbiddenResponse,
    RunsResumeReviewCreateBadRequestResponse,
    RunsResumeReviewCreateForbiddenResponse,
    StrategyAnalysisAddition,
    StrategyAnalysisChange,
    StrategyAnalysisReview,
    StrategyMergedAnalysisAddition,
    StrategyRunAcknowledge,
    StrategyRunResumeReview,
)
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import TremiApiEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class RunsClient(BaseService):
    """
    Fern-style resource client for RunsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._list_config: SdkConfig = {}
        self._retrieve_config: SdkConfig = {}
        self._acknowledge_create_config: SdkConfig = {}
        self._actions_list_config: SdkConfig = {}
        self._analysis_retrieve_config: SdkConfig = {}
        self._analysis_partial_update_config: SdkConfig = {}
        self._cancel_create_config: SdkConfig = {}
        self._dispatches_list_config: SdkConfig = {}
        self._dispatches_cancel_create_config: SdkConfig = {}
        self._metadata_partial_update_config: SdkConfig = {}
        self._resume_review_create_config: SdkConfig = {}

    def set_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_config = config
        return self

    def set_retrieve_config(self, config: SdkConfig):
        """
        Sets method-level configuration for retrieve.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._retrieve_config = config
        return self

    def set_acknowledge_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for acknowledge_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._acknowledge_create_config = config
        return self

    def set_actions_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for actions_list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._actions_list_config = config
        return self

    def set_analysis_retrieve_config(self, config: SdkConfig):
        """
        Sets method-level configuration for analysis_retrieve.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._analysis_retrieve_config = config
        return self

    def set_analysis_partial_update_config(self, config: SdkConfig):
        """
        Sets method-level configuration for analysis_partial_update.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._analysis_partial_update_config = config
        return self

    def set_cancel_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for cancel_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._cancel_create_config = config
        return self

    def set_dispatches_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for dispatches_list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._dispatches_list_config = config
        return self

    def set_dispatches_cancel_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for dispatches_cancel_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._dispatches_cancel_create_config = config
        return self

    def set_metadata_partial_update_config(self, config: SdkConfig):
        """
        Sets method-level configuration for metadata_partial_update.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._metadata_partial_update_config = config
        return self

    def set_resume_review_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for resume_review_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._resume_review_create_config = config
        return self

    @property
    def with_raw_response(self) -> "RawRunsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawRunsClient(self)

    @cast_models
    def list(
        self,
        *,
        automation: Optional[str] = SENTINEL,
        group: Optional[str] = SENTINEL,
        limit: Optional[int] = SENTINEL,
        metadata: Optional[str] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        ordering: Optional[List[RunsListRequestOrdering]] = SENTINEL,
        search: Optional[str] = SENTINEL,
        status: Optional[List[RunsListRequestStatus]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PaginatedPublicAutomationRunList:
        """
        Return the organization's automation runs, newest first by default. Search by an exact run UUID, the current automation name or description, or a communication recipient. Matching applies before paging, including to runs in batches. Other filters further narrow the results. The communication_run field identifies the linked run in Tremi when available. The recipient projection provides visible destinations, saved contact names, and an eligible configured fallback.

        Minimum key scope is **Read**.

        Parameters
        ----------
        automation : typing.Optional[str]
            Restrict results to runs of the automation with this UUID.

        group : typing.Optional[str]
            Restrict results to runs in the group with this UUID.

        limit : typing.Optional[int]
            Number of results to return per page.

        metadata : typing.Optional[str]
            URL-encoded JSON object for typed or nested matches. Every supplied value must be contained in saved metadata. Objects may have extra keys. Arrays may have extra elements, and element order and duplicates do not affect the match. A JSON string is distinct from a number, boolean or null. Send one metadata filter per request.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        ordering : typing.Optional[typing.Sequence[RunsListRequestOrdering]]
            Ordering

            * `created_at` - Created at
            * `-created_at` - Created at (descending)
            * `updated_at` - Updated at
            * `-updated_at` - Updated at (descending)

        search : typing.Optional[str]
            Exact run UUID, or a case-insensitive substring of the automation's current name or description, a recipient's email address, or a saved recipient contact's first or last name. Recipient phone numbers match digits with or without punctuation. Recipients come from scheduled or dispatched communication.

        status : typing.Optional[typing.Sequence[RunsListRequestStatus]]
            Overall objective lifecycle independent from pursuit delivery.

            * `pending` - Pending
            * `active` - Active
            * `completed` - Completed
            * `unsatisfied` - Unsatisfied
            * `cancelling` - Cancelling
            * `cancelled` - Cancelled
            * `failed` - Failed
            * `expired` - Expired

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedPublicAutomationRunList

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.runs.list(
            automation="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            group="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            limit=4,
            metadata="{\\"source\\":{\\"system\\":\\"crm\\"},\\"tags\\":[\\"follow-up\\"],\\"reviewed\\":false}",
            offset=6,
            ordering=[
                "-created_at"
            ],
            search="search",
            status=[
                "active"
            ],
        )
        """

        Validator(str).is_optional().validate(automation, "automation")
        Validator(str).is_optional().validate(group, "group")
        Validator(int).is_optional().validate(limit, "limit")
        Validator(str).is_optional().validate(metadata, "metadata")
        Validator(int).is_optional().validate(offset, "offset")
        Validator(RunsListRequestOrdering).is_array().is_optional().validate(
            ordering, "ordering"
        )
        Validator(str).is_optional().validate(search, "search")
        Validator(RunsListRequestStatus).is_array().is_optional().validate(
            status, "status"
        )

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/runs/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_query("automation", automation)
            .add_query("group", group)
            .add_query("limit", limit)
            .add_query("metadata", metadata)
            .add_query("offset", offset)
            .add_query("ordering", ordering, explode=False)
            .add_query("search", search)
            .add_query("status", status)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, _response_status, content = self.send_request(serialized_request)
        return _typing_cast(
            PaginatedPublicAutomationRunList,
            (
                None
                if response in (b"", "")
                else (
                    PaginatedPublicAutomationRunList.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PaginatedPublicAutomationRunList, response)
                )
            ),
        )

    @cast_models
    def retrieve(
        self, run_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> PublicAutomationRun:
        """
        Check the run's progress and outcome. Use its id for Automation API requests and its communication_run identifier to open the linked run in Tremi when available. The same recipient projection as the run list identifies eligible contacts and destinations.

        Minimum key scope is **Read**.

        Parameters
        ----------
        run_id : str
            UUID of the automation run. Use the id returned when you start or list runs, or the run_id from a batch row.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicAutomationRun

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.runs.retrieve(
            run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(run_id, "run_id")

        resolved_config = self._get_resolved_config(
            self._retrieve_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/runs/{{run_id}}/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("run_id", run_id)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicAutomationRun,
            (
                None
                if response in (b"", "")
                else (
                    PublicAutomationRun.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicAutomationRun, response)
                )
            ),
        )

    @cast_models
    def acknowledge_create(
        self,
        run_id: str,
        *,
        acknowledgment_revision: int,
        analysis_revision: Optional[int] = SENTINEL,
        confirm_possible_duplicate: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PublicAutomationRun:
        """
        Release the displayed follow-up actions. If a previously acknowledged stage was paused by organization suspension, this continues its pending or scheduled work. Earlier failures keep their recorded outcomes. Confirm possible duplicate effects only when the run's acknowledgment state requires it for a retry.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        run_id : str
            UUID of the automation run. Use the id returned when you start or list runs, or the run_id from a batch row.

        acknowledgment_revision : int
            Revision of the run's review acknowledgment. Send the value from the current analysis to protect against stale edits and actions.

        analysis_revision : typing.Optional[int]
            Revision of the visible analysis. Send the current revision with a correction to avoid overwriting later changes.

        confirm_possible_duplicate : typing.Optional[bool]
            Explicitly confirm that repeating the action may duplicate an external effect.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicAutomationRun

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.runs.acknowledge_create(
            run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            acknowledgment_revision=3,
        )
        """

        Validator(str).validate(run_id, "run_id")

        resolved_config = self._get_resolved_config(
            self._acknowledge_create_config, request_options
        )

        request_body = StrategyRunAcknowledge(
            acknowledgment_revision=acknowledgment_revision,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "analysis_revision": analysis_revision,
                        "confirm_possible_duplicate": confirm_possible_duplicate,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(StrategyRunAcknowledge).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/runs/{{run_id}}/acknowledge/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("run_id", run_id)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(415, ApiErrorDetail)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicAutomationRun,
            (
                None
                if response in (b"", "")
                else (
                    PublicAutomationRun.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicAutomationRun, response)
                )
            ),
        )

    @cast_models
    def actions_list(
        self,
        run_id: str,
        *,
        limit: Optional[int] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PaginatedPublicActionExecutionList:
        """
        View the status and available controls for manual and completion actions in a run.

        Minimum key scope is **Read**.

        Parameters
        ----------
        run_id : str
            UUID of the automation run. Use the id returned when you start or list runs, or the run_id from a batch row.

        limit : typing.Optional[int]
            Number of results to return per page.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedPublicActionExecutionList

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.runs.actions_list(
            run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            limit=0,
            offset=8,
        )
        """

        Validator(str).validate(run_id, "run_id")
        Validator(int).is_optional().validate(limit, "limit")
        Validator(int).is_optional().validate(offset, "offset")

        resolved_config = self._get_resolved_config(
            self._actions_list_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/runs/{{run_id}}/actions/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("run_id", run_id)
            .add_query("limit", limit)
            .add_query("offset", offset)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PaginatedPublicActionExecutionList,
            (
                None
                if response in (b"", "")
                else (
                    PaginatedPublicActionExecutionList.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PaginatedPublicActionExecutionList, response)
                )
            ),
        )

    @cast_models
    def analysis_retrieve(
        self, run_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> StrategyAnalysisReview:
        """
        Read the run's analysis results, including current corrections and computed values.

        Minimum key scope is **Read**.

        Parameters
        ----------
        run_id : str
            UUID of the automation run. Use the id returned when you start or list runs, or the run_id from a batch row.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyAnalysisReview

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.runs.analysis_retrieve(
            run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(run_id, "run_id")

        resolved_config = self._get_resolved_config(
            self._analysis_retrieve_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/runs/{{run_id}}/analysis/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("run_id", run_id)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            StrategyAnalysisReview,
            (
                None
                if response in (b"", "")
                else (
                    StrategyAnalysisReview.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(StrategyAnalysisReview, response)
                )
            ),
        )

    @cast_models
    def analysis_partial_update(
        self,
        run_id: str,
        *,
        analysis_revision: Optional[int] = SENTINEL,
        acknowledgment_revision: Optional[int] = SENTINEL,
        changes: Optional[List[StrategyAnalysisChange]] = SENTINEL,
        additions: Optional[List[StrategyAnalysisAddition]] = SENTINEL,
        merged_changes: Optional[List[StrategyAnalysisChange]] = SENTINEL,
        merged_additions: Optional[List[StrategyMergedAnalysisAddition]] = SENTINEL,
        computed_changes: Optional[List[StrategyAnalysisChange]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> StrategyAnalysisReview:
        """
        Save a writer's correction batch, or reject a stale revision with 409.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        run_id : str
            UUID of the automation run. Use the id returned when you start or list runs, or the run_id from a batch row.

        analysis_revision : typing.Optional[int]
            Revision of the visible analysis. Send the current revision with a correction to avoid overwriting later changes.

        acknowledgment_revision : typing.Optional[int]
            Revision of the run's review acknowledgment. Send the value from the current analysis to protect against stale edits and actions.

        changes : typing.Optional[typing.Sequence[StrategyAnalysisChange]]
            Existing captured or computed values to update in this correction.

        additions : typing.Optional[typing.Sequence[StrategyAnalysisAddition]]
            New analysis fields to save together with this correction.

        merged_changes : typing.Optional[typing.Sequence[StrategyAnalysisChange]]
            Corrections applied to existing fields in the merged result.

        merged_additions : typing.Optional[typing.Sequence[StrategyMergedAnalysisAddition]]
            New fields to add to the merged workflow results.

        computed_changes : typing.Optional[typing.Sequence[StrategyAnalysisChange]]
            Corrections to values produced by the run's configured calculations.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyAnalysisReview

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.runs.analysis_partial_update(
            run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(run_id, "run_id")

        resolved_config = self._get_resolved_config(
            self._analysis_partial_update_config, request_options
        )

        request_body = PatchedStrategyAnalysisCorrection(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "analysis_revision": analysis_revision,
                        "acknowledgment_revision": acknowledgment_revision,
                        "changes": changes,
                        "additions": additions,
                        "merged_changes": merged_changes,
                        "merged_additions": merged_additions,
                        "computed_changes": computed_changes,
                    }.items()
                    if v is not SENTINEL
                }
            )
        )
        Validator(PatchedStrategyAnalysisCorrection).is_optional().validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/runs/{{run_id}}/analysis/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("run_id", run_id)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(415, ApiErrorDetail)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            StrategyAnalysisReview,
            (
                None
                if response in (b"", "")
                else (
                    StrategyAnalysisReview.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(StrategyAnalysisReview, response)
                )
            ),
        )

    @cast_models
    def cancel_create(
        self, run_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> PublicAutomationRun:
        """
        Cancel an active run while preserving already-started attempts.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        run_id : str
            UUID of the automation run. Use the id returned when you start or list runs, or the run_id from a batch row.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicAutomationRun

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.runs.cancel_create(
            run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(run_id, "run_id")

        resolved_config = self._get_resolved_config(
            self._cancel_create_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/runs/{{run_id}}/cancel/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("run_id", run_id)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .serialize()
            .set_method("POST")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicAutomationRun,
            (
                None
                if response in (b"", "")
                else (
                    PublicAutomationRun.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicAutomationRun, response)
                )
            ),
        )

    @cast_models
    def dispatches_list(
        self,
        run_id: str,
        *,
        limit: Optional[int] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PaginatedPublicRunDispatchList:
        """
        Return outreach steps in execution order. Scheduled and paused steps appear before execution with a null dispatch ID and no attempts. Plans cancelled before dispatch and runs without outreach return an empty list. When dispatches are created, each step includes its recorded attempts in attempt order.

        Minimum key scope is **Read**.

        Parameters
        ----------
        run_id : str
            UUID of the automation run. Use the id returned when you start or list runs, or the run_id from a batch row.

        limit : typing.Optional[int]
            Number of results to return per page.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedPublicRunDispatchList

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.runs.dispatches_list(
            run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            limit=3,
            offset=1,
        )
        """

        Validator(str).validate(run_id, "run_id")
        Validator(int).is_optional().validate(limit, "limit")
        Validator(int).is_optional().validate(offset, "offset")

        resolved_config = self._get_resolved_config(
            self._dispatches_list_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/runs/{{run_id}}/dispatches/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("run_id", run_id)
            .add_query("limit", limit)
            .add_query("offset", offset)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PaginatedPublicRunDispatchList,
            (
                None
                if response in (b"", "")
                else (
                    PaginatedPublicRunDispatchList.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PaginatedPublicRunDispatchList, response)
                )
            ),
        )

    @cast_models
    def dispatches_cancel_create(
        self,
        run_id: str,
        dispatch_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> PublicDispatchCancellation:
        """
        Use a persisted dispatch_id from the run's dispatch list. Null IDs represent planned work and cannot be cancelled individually. Scheduled, queued and paused dispatches can be cancelled. Repeating cancellation returns the cancelled status. Work that has started or reached another terminal state returns HTTP 409. Refresh the dispatch list to see the actual outcome. This targets only the selected communication.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        run_id : str
            UUID of the automation run. Use the id returned when you start or list runs, or the run_id from a batch row.

        dispatch_id : str
            Persisted communication UUID from the selected run’s dispatch list. Planned rows with null IDs cannot be cancelled individually.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicDispatchCancellation

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.runs.dispatches_cancel_create(
            dispatch_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(dispatch_id, "dispatch_id")
        Validator(str).validate(run_id, "run_id")

        resolved_config = self._get_resolved_config(
            self._dispatches_cancel_create_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/runs/{{run_id}}/dispatches/{{dispatch_id}}/cancel/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("dispatch_id", dispatch_id)
            .add_path("run_id", run_id)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .serialize()
            .set_method("POST")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicDispatchCancellation,
            (
                None
                if response in (b"", "")
                else (
                    PublicDispatchCancellation.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicDispatchCancellation, response)
                )
            ),
        )

    @cast_models
    def metadata_partial_update(
        self,
        run_id: str,
        *,
        metadata: Optional[dict] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> RunMetadataPatch:
        """
        Set caller-chosen metadata keys on this run at any stage, including after completion. Each supplied value replaces its previous value in full. Omitted keys keep their values, and JSON null is stored as a value. Omitting metadata or sending an empty object returns the current metadata without changes.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        run_id : str
            UUID of the automation run. Use the id returned when you start or list runs, or the run_id from a batch row.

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
        client.runs.metadata_partial_update(
            run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            metadata={
                "reviewed": True,
                "source": {
                    "record_id": "0012"
                }
            },
        )
        """

        Validator(str).validate(run_id, "run_id")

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
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/runs/{{run_id}}/metadata/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("run_id", run_id)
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
    def resume_review_create(
        self,
        run_id: str,
        *,
        acknowledgment_revision: int,
        analysis_revision: int,
        review_action_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> PublicAutomationRun:
        """
        Resume the displayed gate without retrying earlier actions.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        run_id : str
            UUID of the automation run. Use the id returned when you start or list runs, or the run_id from a batch row.

        acknowledgment_revision : int
            Revision of the run's review acknowledgment. Send the value from the current analysis to protect against stale edits and actions.

        analysis_revision : int
            Revision of the visible analysis. Send the current revision with a correction to avoid overwriting later changes.

        review_action_id : str
            ID of the action that is waiting for the caller's review.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicAutomationRun

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.runs.resume_review_create(
            run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            acknowledgment_revision=2,
            analysis_revision=7,
            review_action_id="e05bf396-c1fa-4c58-a867-bf9857f16171",
        )
        """

        Validator(str).validate(run_id, "run_id")

        resolved_config = self._get_resolved_config(
            self._resume_review_create_config, request_options
        )

        request_body = StrategyRunResumeReview(
            acknowledgment_revision=acknowledgment_revision,
            analysis_revision=analysis_revision,
            review_action_id=review_action_id,
        )
        Validator(StrategyRunResumeReview).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/runs/{{run_id}}/resume-review/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("run_id", run_id)
            .add_error(401, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(415, ApiErrorDetail)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicAutomationRun,
            (
                None
                if response in (b"", "")
                else (
                    PublicAutomationRun.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicAutomationRun, response)
                )
            ),
        )


class RawRunsClient:
    """
    Raw-response client for RunsClient.

    Each method delegates to the matching :class:`RunsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: RunsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        automation: Optional[str] = SENTINEL,
        group: Optional[str] = SENTINEL,
        limit: Optional[int] = SENTINEL,
        metadata: Optional[str] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        ordering: Optional[List[RunsListRequestOrdering]] = SENTINEL,
        search: Optional[str] = SENTINEL,
        status: Optional[List[RunsListRequestStatus]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedPublicAutomationRunList]:
        data = RunsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "automation": automation,
                        "group": group,
                        "limit": limit,
                        "metadata": metadata,
                        "offset": offset,
                        "ordering": ordering,
                        "search": search,
                        "status": status,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def retrieve(
        self, run_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicAutomationRun]:
        data = RunsClient.retrieve(
            self._client, run_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def acknowledge_create(
        self,
        run_id: str,
        *,
        acknowledgment_revision: int,
        analysis_revision: Optional[int] = SENTINEL,
        confirm_possible_duplicate: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicAutomationRun]:
        data = RunsClient.acknowledge_create(
            self._client,
            run_id,
            acknowledgment_revision=acknowledgment_revision,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "analysis_revision": analysis_revision,
                        "confirm_possible_duplicate": confirm_possible_duplicate,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def actions_list(
        self,
        run_id: str,
        *,
        limit: Optional[int] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedPublicActionExecutionList]:
        data = RunsClient.actions_list(
            self._client,
            run_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"limit": limit, "offset": offset}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def analysis_retrieve(
        self, run_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[StrategyAnalysisReview]:
        data = RunsClient.analysis_retrieve(
            self._client, run_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def analysis_partial_update(
        self,
        run_id: str,
        *,
        analysis_revision: Optional[int] = SENTINEL,
        acknowledgment_revision: Optional[int] = SENTINEL,
        changes: Optional[List[StrategyAnalysisChange]] = SENTINEL,
        additions: Optional[List[StrategyAnalysisAddition]] = SENTINEL,
        merged_changes: Optional[List[StrategyAnalysisChange]] = SENTINEL,
        merged_additions: Optional[List[StrategyMergedAnalysisAddition]] = SENTINEL,
        computed_changes: Optional[List[StrategyAnalysisChange]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[StrategyAnalysisReview]:
        data = RunsClient.analysis_partial_update(
            self._client,
            run_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "analysis_revision": analysis_revision,
                        "acknowledgment_revision": acknowledgment_revision,
                        "changes": changes,
                        "additions": additions,
                        "merged_changes": merged_changes,
                        "merged_additions": merged_additions,
                        "computed_changes": computed_changes,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def cancel_create(
        self, run_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicAutomationRun]:
        data = RunsClient.cancel_create(
            self._client, run_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def dispatches_list(
        self,
        run_id: str,
        *,
        limit: Optional[int] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedPublicRunDispatchList]:
        data = RunsClient.dispatches_list(
            self._client,
            run_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"limit": limit, "offset": offset}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def dispatches_cancel_create(
        self,
        run_id: str,
        dispatch_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicDispatchCancellation]:
        data = RunsClient.dispatches_cancel_create(
            self._client, run_id, dispatch_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def metadata_partial_update(
        self,
        run_id: str,
        *,
        metadata: Optional[dict] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RunMetadataPatch]:
        data = RunsClient.metadata_partial_update(
            self._client,
            run_id,
            **dict[str, Any](
                {k: v for k, v in {"metadata": metadata}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def resume_review_create(
        self,
        run_id: str,
        *,
        acknowledgment_revision: int,
        analysis_revision: int,
        review_action_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicAutomationRun]:
        data = RunsClient.resume_review_create(
            self._client,
            run_id,
            acknowledgment_revision=acknowledgment_revision,
            analysis_revision=analysis_revision,
            review_action_id=review_action_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncRunsClient(RunsClient):
    """
    Async wrapper for RunsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawRunsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawRunsClient(self)

    def list(
        self,
        *,
        automation: Optional[str] = SENTINEL,
        group: Optional[str] = SENTINEL,
        limit: Optional[int] = SENTINEL,
        metadata: Optional[str] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        ordering: Optional[List[RunsListRequestOrdering]] = SENTINEL,
        search: Optional[str] = SENTINEL,
        status: Optional[List[RunsListRequestStatus]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PaginatedPublicAutomationRunList]:  # type: ignore[override]
        """
        Return the organization's automation runs, newest first by default. Search by an exact run UUID, the current automation name or description, or a communication recipient. Matching applies before paging, including to runs in batches. Other filters further narrow the results. The communication_run field identifies the linked run in Tremi when available. The recipient projection provides visible destinations, saved contact names, and an eligible configured fallback.

        Minimum key scope is **Read**.

        Parameters
        ----------
        automation : typing.Optional[str]
            Restrict results to runs of the automation with this UUID.

        group : typing.Optional[str]
            Restrict results to runs in the group with this UUID.

        limit : typing.Optional[int]
            Number of results to return per page.

        metadata : typing.Optional[str]
            URL-encoded JSON object for typed or nested matches. Every supplied value must be contained in saved metadata. Objects may have extra keys. Arrays may have extra elements, and element order and duplicates do not affect the match. A JSON string is distinct from a number, boolean or null. Send one metadata filter per request.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        ordering : typing.Optional[typing.Sequence[RunsListRequestOrdering]]
            Ordering

            * `created_at` - Created at
            * `-created_at` - Created at (descending)
            * `updated_at` - Updated at
            * `-updated_at` - Updated at (descending)

        search : typing.Optional[str]
            Exact run UUID, or a case-insensitive substring of the automation's current name or description, a recipient's email address, or a saved recipient contact's first or last name. Recipient phone numbers match digits with or without punctuation. Recipients come from scheduled or dispatched communication.

        status : typing.Optional[typing.Sequence[RunsListRequestStatus]]
            Overall objective lifecycle independent from pursuit delivery.

            * `pending` - Pending
            * `active` - Active
            * `completed` - Completed
            * `unsatisfied` - Unsatisfied
            * `cancelling` - Cancelling
            * `cancelled` - Cancelled
            * `failed` - Failed
            * `expired` - Expired

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedPublicAutomationRunList

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.runs.list(
                automation="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                group="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                limit=4,
                metadata="{\\"source\\":{\\"system\\":\\"crm\\"},\\"tags\\":[\\"follow-up\\"],\\"reviewed\\":false}",
                offset=6,
                ordering=[
                    "-created_at"
                ],
                search="search",
                status=[
                    "active"
                ],
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "automation": automation,
                        "group": group,
                        "limit": limit,
                        "metadata": metadata,
                        "offset": offset,
                        "ordering": ordering,
                        "search": search,
                        "status": status,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def retrieve(
        self, run_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[PublicAutomationRun]:  # type: ignore[override]
        """
        Check the run's progress and outcome. Use its id for Automation API requests and its communication_run identifier to open the linked run in Tremi when available. The same recipient projection as the run list identifies eligible contacts and destinations.

        Minimum key scope is **Read**.

        Parameters
        ----------
        run_id : str
            UUID of the automation run. Use the id returned when you start or list runs, or the run_id from a batch row.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicAutomationRun

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.runs.retrieve(
                run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().retrieve)(run_id, request_options=request_options)

    def acknowledge_create(
        self,
        run_id: str,
        *,
        acknowledgment_revision: int,
        analysis_revision: Optional[int] = SENTINEL,
        confirm_possible_duplicate: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PublicAutomationRun]:  # type: ignore[override]
        """
        Release the displayed follow-up actions. If a previously acknowledged stage was paused by organization suspension, this continues its pending or scheduled work. Earlier failures keep their recorded outcomes. Confirm possible duplicate effects only when the run's acknowledgment state requires it for a retry.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        run_id : str
            UUID of the automation run. Use the id returned when you start or list runs, or the run_id from a batch row.

        acknowledgment_revision : int
            Revision of the run's review acknowledgment. Send the value from the current analysis to protect against stale edits and actions.

        analysis_revision : typing.Optional[int]
            Revision of the visible analysis. Send the current revision with a correction to avoid overwriting later changes.

        confirm_possible_duplicate : typing.Optional[bool]
            Explicitly confirm that repeating the action may duplicate an external effect.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicAutomationRun

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.runs.acknowledge_create(
                run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                acknowledgment_revision=3,
            )


        asyncio.run(main())
        """
        return to_async(super().acknowledge_create)(
            run_id,
            acknowledgment_revision=acknowledgment_revision,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "analysis_revision": analysis_revision,
                        "confirm_possible_duplicate": confirm_possible_duplicate,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def actions_list(
        self,
        run_id: str,
        *,
        limit: Optional[int] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PaginatedPublicActionExecutionList]:  # type: ignore[override]
        """
        View the status and available controls for manual and completion actions in a run.

        Minimum key scope is **Read**.

        Parameters
        ----------
        run_id : str
            UUID of the automation run. Use the id returned when you start or list runs, or the run_id from a batch row.

        limit : typing.Optional[int]
            Number of results to return per page.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedPublicActionExecutionList

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.runs.actions_list(
                run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                limit=0,
                offset=8,
            )


        asyncio.run(main())
        """
        return to_async(super().actions_list)(
            run_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"limit": limit, "offset": offset}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def analysis_retrieve(
        self, run_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[StrategyAnalysisReview]:  # type: ignore[override]
        """
        Read the run's analysis results, including current corrections and computed values.

        Minimum key scope is **Read**.

        Parameters
        ----------
        run_id : str
            UUID of the automation run. Use the id returned when you start or list runs, or the run_id from a batch row.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyAnalysisReview

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.runs.analysis_retrieve(
                run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().analysis_retrieve)(
            run_id, request_options=request_options
        )

    def analysis_partial_update(
        self,
        run_id: str,
        *,
        analysis_revision: Optional[int] = SENTINEL,
        acknowledgment_revision: Optional[int] = SENTINEL,
        changes: Optional[List[StrategyAnalysisChange]] = SENTINEL,
        additions: Optional[List[StrategyAnalysisAddition]] = SENTINEL,
        merged_changes: Optional[List[StrategyAnalysisChange]] = SENTINEL,
        merged_additions: Optional[List[StrategyMergedAnalysisAddition]] = SENTINEL,
        computed_changes: Optional[List[StrategyAnalysisChange]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[StrategyAnalysisReview]:  # type: ignore[override]
        """
        Save a writer's correction batch, or reject a stale revision with 409.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        run_id : str
            UUID of the automation run. Use the id returned when you start or list runs, or the run_id from a batch row.

        analysis_revision : typing.Optional[int]
            Revision of the visible analysis. Send the current revision with a correction to avoid overwriting later changes.

        acknowledgment_revision : typing.Optional[int]
            Revision of the run's review acknowledgment. Send the value from the current analysis to protect against stale edits and actions.

        changes : typing.Optional[typing.Sequence[StrategyAnalysisChange]]
            Existing captured or computed values to update in this correction.

        additions : typing.Optional[typing.Sequence[StrategyAnalysisAddition]]
            New analysis fields to save together with this correction.

        merged_changes : typing.Optional[typing.Sequence[StrategyAnalysisChange]]
            Corrections applied to existing fields in the merged result.

        merged_additions : typing.Optional[typing.Sequence[StrategyMergedAnalysisAddition]]
            New fields to add to the merged workflow results.

        computed_changes : typing.Optional[typing.Sequence[StrategyAnalysisChange]]
            Corrections to values produced by the run's configured calculations.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyAnalysisReview

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.runs.analysis_partial_update(
                run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().analysis_partial_update)(
            run_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "analysis_revision": analysis_revision,
                        "acknowledgment_revision": acknowledgment_revision,
                        "changes": changes,
                        "additions": additions,
                        "merged_changes": merged_changes,
                        "merged_additions": merged_additions,
                        "computed_changes": computed_changes,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def cancel_create(
        self, run_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[PublicAutomationRun]:  # type: ignore[override]
        """
        Cancel an active run while preserving already-started attempts.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        run_id : str
            UUID of the automation run. Use the id returned when you start or list runs, or the run_id from a batch row.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicAutomationRun

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.runs.cancel_create(
                run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().cancel_create)(run_id, request_options=request_options)

    def dispatches_list(
        self,
        run_id: str,
        *,
        limit: Optional[int] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PaginatedPublicRunDispatchList]:  # type: ignore[override]
        """
        Return outreach steps in execution order. Scheduled and paused steps appear before execution with a null dispatch ID and no attempts. Plans cancelled before dispatch and runs without outreach return an empty list. When dispatches are created, each step includes its recorded attempts in attempt order.

        Minimum key scope is **Read**.

        Parameters
        ----------
        run_id : str
            UUID of the automation run. Use the id returned when you start or list runs, or the run_id from a batch row.

        limit : typing.Optional[int]
            Number of results to return per page.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedPublicRunDispatchList

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.runs.dispatches_list(
                run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                limit=3,
                offset=1,
            )


        asyncio.run(main())
        """
        return to_async(super().dispatches_list)(
            run_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"limit": limit, "offset": offset}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def dispatches_cancel_create(
        self,
        run_id: str,
        dispatch_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PublicDispatchCancellation]:  # type: ignore[override]
        """
        Use a persisted dispatch_id from the run's dispatch list. Null IDs represent planned work and cannot be cancelled individually. Scheduled, queued and paused dispatches can be cancelled. Repeating cancellation returns the cancelled status. Work that has started or reached another terminal state returns HTTP 409. Refresh the dispatch list to see the actual outcome. This targets only the selected communication.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        run_id : str
            UUID of the automation run. Use the id returned when you start or list runs, or the run_id from a batch row.

        dispatch_id : str
            Persisted communication UUID from the selected run’s dispatch list. Planned rows with null IDs cannot be cancelled individually.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicDispatchCancellation

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.runs.dispatches_cancel_create(
                dispatch_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().dispatches_cancel_create)(
            run_id, dispatch_id, request_options=request_options
        )

    def metadata_partial_update(
        self,
        run_id: str,
        *,
        metadata: Optional[dict] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[RunMetadataPatch]:  # type: ignore[override]
        """
        Set caller-chosen metadata keys on this run at any stage, including after completion. Each supplied value replaces its previous value in full. Omitted keys keep their values, and JSON null is stored as a value. Omitting metadata or sending an empty object returns the current metadata without changes.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        run_id : str
            UUID of the automation run. Use the id returned when you start or list runs, or the run_id from a batch row.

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
            await client.runs.metadata_partial_update(
                run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                metadata={
                    "reviewed": True,
                    "source": {
                        "record_id": "0012"
                    }
                },
            )


        asyncio.run(main())
        """
        return to_async(super().metadata_partial_update)(
            run_id,
            **dict[str, Any](
                {k: v for k, v in {"metadata": metadata}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )

    def resume_review_create(
        self,
        run_id: str,
        *,
        acknowledgment_revision: int,
        analysis_revision: int,
        review_action_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PublicAutomationRun]:  # type: ignore[override]
        """
        Resume the displayed gate without retrying earlier actions.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        run_id : str
            UUID of the automation run. Use the id returned when you start or list runs, or the run_id from a batch row.

        acknowledgment_revision : int
            Revision of the run's review acknowledgment. Send the value from the current analysis to protect against stale edits and actions.

        analysis_revision : int
            Revision of the visible analysis. Send the current revision with a correction to avoid overwriting later changes.

        review_action_id : str
            ID of the action that is waiting for the caller's review.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicAutomationRun

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.runs.resume_review_create(
                run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                acknowledgment_revision=2,
                analysis_revision=7,
                review_action_id="e05bf396-c1fa-4c58-a867-bf9857f16171",
            )


        asyncio.run(main())
        """
        return to_async(super().resume_review_create)(
            run_id,
            acknowledgment_revision=acknowledgment_revision,
            analysis_revision=analysis_revision,
            review_action_id=review_action_id,
            request_options=request_options,
        )


class AsyncRawRunsClient:
    """
    Async raw-response client for AsyncRunsClient.
    """

    def __init__(self, client: AsyncRunsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        automation: Optional[str] = SENTINEL,
        group: Optional[str] = SENTINEL,
        limit: Optional[int] = SENTINEL,
        metadata: Optional[str] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        ordering: Optional[List[RunsListRequestOrdering]] = SENTINEL,
        search: Optional[str] = SENTINEL,
        status: Optional[List[RunsListRequestStatus]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedPublicAutomationRunList]:
        data = await AsyncRunsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "automation": automation,
                        "group": group,
                        "limit": limit,
                        "metadata": metadata,
                        "offset": offset,
                        "ordering": ordering,
                        "search": search,
                        "status": status,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def retrieve(
        self, run_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicAutomationRun]:
        data = await AsyncRunsClient.retrieve(
            self._client, run_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def acknowledge_create(
        self,
        run_id: str,
        *,
        acknowledgment_revision: int,
        analysis_revision: Optional[int] = SENTINEL,
        confirm_possible_duplicate: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicAutomationRun]:
        data = await AsyncRunsClient.acknowledge_create(
            self._client,
            run_id,
            acknowledgment_revision=acknowledgment_revision,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "analysis_revision": analysis_revision,
                        "confirm_possible_duplicate": confirm_possible_duplicate,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def actions_list(
        self,
        run_id: str,
        *,
        limit: Optional[int] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedPublicActionExecutionList]:
        data = await AsyncRunsClient.actions_list(
            self._client,
            run_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"limit": limit, "offset": offset}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def analysis_retrieve(
        self, run_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[StrategyAnalysisReview]:
        data = await AsyncRunsClient.analysis_retrieve(
            self._client, run_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def analysis_partial_update(
        self,
        run_id: str,
        *,
        analysis_revision: Optional[int] = SENTINEL,
        acknowledgment_revision: Optional[int] = SENTINEL,
        changes: Optional[List[StrategyAnalysisChange]] = SENTINEL,
        additions: Optional[List[StrategyAnalysisAddition]] = SENTINEL,
        merged_changes: Optional[List[StrategyAnalysisChange]] = SENTINEL,
        merged_additions: Optional[List[StrategyMergedAnalysisAddition]] = SENTINEL,
        computed_changes: Optional[List[StrategyAnalysisChange]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[StrategyAnalysisReview]:
        data = await AsyncRunsClient.analysis_partial_update(
            self._client,
            run_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "analysis_revision": analysis_revision,
                        "acknowledgment_revision": acknowledgment_revision,
                        "changes": changes,
                        "additions": additions,
                        "merged_changes": merged_changes,
                        "merged_additions": merged_additions,
                        "computed_changes": computed_changes,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def cancel_create(
        self, run_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicAutomationRun]:
        data = await AsyncRunsClient.cancel_create(
            self._client, run_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def dispatches_list(
        self,
        run_id: str,
        *,
        limit: Optional[int] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedPublicRunDispatchList]:
        data = await AsyncRunsClient.dispatches_list(
            self._client,
            run_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"limit": limit, "offset": offset}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def dispatches_cancel_create(
        self,
        run_id: str,
        dispatch_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicDispatchCancellation]:
        data = await AsyncRunsClient.dispatches_cancel_create(
            self._client, run_id, dispatch_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def metadata_partial_update(
        self,
        run_id: str,
        *,
        metadata: Optional[dict] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RunMetadataPatch]:
        data = await AsyncRunsClient.metadata_partial_update(
            self._client,
            run_id,
            **dict[str, Any](
                {k: v for k, v in {"metadata": metadata}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def resume_review_create(
        self,
        run_id: str,
        *,
        acknowledgment_revision: int,
        analysis_revision: int,
        review_action_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicAutomationRun]:
        data = await AsyncRunsClient.resume_review_create(
            self._client,
            run_id,
            acknowledgment_revision=acknowledgment_revision,
            analysis_revision=analysis_revision,
            review_action_id=review_action_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
