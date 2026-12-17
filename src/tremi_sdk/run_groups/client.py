from typing import Any, Optional, cast as _typing_cast, List, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.run_groups_resume_create_forbidden_response import (
    RunGroupsResumeCreateForbiddenResponse_adapter,
)
from ..types.run_groups_pause_create_forbidden_response import (
    RunGroupsPauseCreateForbiddenResponse_adapter,
)
from ..types.run_groups_metadata_partial_update_forbidden_response import (
    RunGroupsMetadataPartialUpdateForbiddenResponse_adapter,
)
from ..types.run_groups_metadata_partial_update_bad_request_response import (
    RunGroupsMetadataPartialUpdateBadRequestResponse_adapter,
)
from ..types.run_groups_list_bad_request_response import (
    RunGroupsListBadRequestResponse_adapter,
)
from ..types.run_groups_cancel_create_forbidden_response import (
    RunGroupsCancelCreateForbiddenResponse_adapter,
)
from ..types import (
    ApiErrorDetail,
    PaginatedPublicRunGroupList,
    PaginatedPublicRunGroupRowList,
    PatchedRunMetadataPatch,
    PublicApiSuspensionError,
    PublicRunGroup,
    PublicRunGroupAction,
    RunGroupsCancelCreateForbiddenResponse,
    RunGroupsListBadRequestResponse,
    RunGroupsListRequestOrdering,
    RunGroupsListRequestStatus,
    RunGroupsMetadataPartialUpdateBadRequestResponse,
    RunGroupsMetadataPartialUpdateForbiddenResponse,
    RunGroupsPauseCreateForbiddenResponse,
    RunGroupsResumeCreateForbiddenResponse,
    RunMetadataPatch,
)
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import TremiApiEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class RunGroupsClient(BaseService):
    """
    Fern-style resource client for RunGroupsClient.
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
        self._cancel_create_config: SdkConfig = {}
        self._metadata_partial_update_config: SdkConfig = {}
        self._pause_create_config: SdkConfig = {}
        self._resume_create_config: SdkConfig = {}
        self._rows_list_config: SdkConfig = {}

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

    def set_cancel_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for cancel_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._cancel_create_config = config
        return self

    def set_metadata_partial_update_config(self, config: SdkConfig):
        """
        Sets method-level configuration for metadata_partial_update.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._metadata_partial_update_config = config
        return self

    def set_pause_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for pause_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._pause_create_config = config
        return self

    def set_resume_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for resume_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._resume_create_config = config
        return self

    def set_rows_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for rows_list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._rows_list_config = config
        return self

    @property
    def with_raw_response(self) -> "RawRunGroupsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawRunGroupsClient(self)

    @cast_models
    def list(
        self,
        *,
        created_at_after: Optional[str] = SENTINEL,
        created_at_before: Optional[str] = SENTINEL,
        limit: Optional[int] = SENTINEL,
        metadata: Optional[str] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        ordering: Optional[List[RunGroupsListRequestOrdering]] = SENTINEL,
        search: Optional[str] = SENTINEL,
        status: Optional[RunGroupsListRequestStatus] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PaginatedPublicRunGroupList:
        """
        Return batches in the organization, newest first by default. A recipient can match any member of a batch. Each matching batch still reports counts for all its members.

        Minimum key scope is **Read**.

        Parameters
        ----------
        created_at_after : typing.Optional[str]
            Include only groups created at or after this offset-bearing timestamp.

        created_at_before : typing.Optional[str]
            Include only groups created at or before this offset-bearing timestamp.

        limit : typing.Optional[int]
            Number of results to return per page.

        metadata : typing.Optional[str]
            URL-encoded JSON object for typed or nested matches. Every supplied value must be contained in saved metadata. Objects may have extra keys. Arrays may have extra elements, and element order and duplicates do not affect the match. A JSON string is distinct from a number, boolean or null. Send one metadata filter per request.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        ordering : typing.Optional[typing.Sequence[RunGroupsListRequestOrdering]]
            Ordering

            * `created_at` - Created at
            * `-created_at` - Created at (descending)
            * `name` - Name
            * `-name` - Name (descending)
            * `status` - Status
            * `-status` - Status (descending)

        search : typing.Optional[str]
            Exact batch UUID, or a case-insensitive substring of the batch name, its automation's current name or description, a recipient's email address, or a saved recipient contact's first or last name. Recipient phone numbers match digits with or without punctuation. Recipients come from scheduled or dispatched communication. A Read key can find a recipient even if the source input is masked in responses.

        status : typing.Optional[RunGroupsListRequestStatus]
            Rolled-up lifecycle status of the group's communication runs.

            * `pending` - Pending
            * `in_progress` - In progress
            * `paused` - Paused
            * `cancelling` - Cancelling
            * `cancelled` - Cancelled
            * `completed` - Completed

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedPublicRunGroupList

        Examples
        --------
        from tremi_sdk import TremiApi
        from tremi_sdk.types import RunGroupsListRequestStatus

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.run_groups.list(
            created_at_after="2023-07-20T21:03:51.582Z",
            created_at_before="2023-07-20T21:03:51.582Z",
            limit=0,
            metadata="{\\"source\\":{\\"system\\":\\"crm\\"},\\"tags\\":[\\"follow-up\\"],\\"reviewed\\":false}",
            offset=10,
            ordering=[
                "-created_at"
            ],
            search="search",
            status="cancelled",
        )
        """

        Validator(str).is_optional().validate(created_at_after, "created_at_after")
        Validator(str).is_optional().validate(created_at_before, "created_at_before")
        Validator(int).is_optional().validate(limit, "limit")
        Validator(str).is_optional().validate(metadata, "metadata")
        Validator(int).is_optional().validate(offset, "offset")
        Validator(RunGroupsListRequestOrdering).is_array().is_optional().validate(
            ordering, "ordering"
        )
        Validator(str).is_optional().validate(search, "search")
        Validator(RunGroupsListRequestStatus).is_optional().validate(status, "status")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/run-groups/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_query("created_at_after", created_at_after)
            .add_query("created_at_before", created_at_before)
            .add_query("limit", limit)
            .add_query("metadata", metadata)
            .add_query("offset", offset)
            .add_query("ordering", ordering, explode=False)
            .add_query("search", search)
            .add_query("status", status)
            .add_error(401, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, _response_status, content = self.send_request(serialized_request)
        return _typing_cast(
            PaginatedPublicRunGroupList,
            (
                None
                if response in (b"", "")
                else (
                    PaginatedPublicRunGroupList.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PaginatedPublicRunGroupList, response)
                )
            ),
        )

    @cast_models
    def retrieve(
        self, group_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> PublicRunGroup:
        """
        Read current group status, member counts, metadata and available controls.

        Minimum key scope is **Read**.

        Parameters
        ----------
        group_id : str
            UUID of the run group. Use the group_id returned by batch submission or the id from the run group list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicRunGroup

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.run_groups.retrieve(
            group_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(group_id, "group_id")

        resolved_config = self._get_resolved_config(
            self._retrieve_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/run-groups/{{group_id}}/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("group_id", group_id)
            .add_error(401, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicRunGroup,
            (
                None
                if response in (b"", "")
                else (
                    PublicRunGroup.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicRunGroup, response)
                )
            ),
        )

    @cast_models
    def cancel_create(
        self, group_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> PublicRunGroupAction:
        """
        Request cancellation of eligible runs. Finished and otherwise ineligible runs remain unchanged.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        group_id : str
            UUID of the run group. Use the group_id returned by batch submission or the id from the run group list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicRunGroupAction

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.run_groups.cancel_create(
            group_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(group_id, "group_id")

        resolved_config = self._get_resolved_config(
            self._cancel_create_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/run-groups/{{group_id}}/cancel/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("group_id", group_id)
            .add_error(401, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
            .serialize()
            .set_method("POST")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicRunGroupAction,
            (
                None
                if response in (b"", "")
                else (
                    PublicRunGroupAction.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicRunGroupAction, response)
                )
            ),
        )

    @cast_models
    def metadata_partial_update(
        self,
        group_id: str,
        *,
        metadata: Optional[dict] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> RunMetadataPatch:
        """
        Set caller-chosen metadata keys on this run group at any stage, including after completion. Each supplied value replaces its previous value in full. Omitted keys keep their values, and JSON null is stored as a value. Omitting metadata or sending an empty object returns the current metadata without changes.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        group_id : str
            UUID of the run group. Use the group_id returned by batch submission or the id from the run group list.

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
        client.run_groups.metadata_partial_update(
            group_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            metadata={
                "reviewed": True,
                "source": {
                    "record_id": "0012"
                }
            },
        )
        """

        Validator(str).validate(group_id, "group_id")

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
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/run-groups/{{group_id}}/metadata/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("group_id", group_id)
            .add_error(401, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(415, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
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
    def pause_create(
        self, group_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> PublicRunGroupAction:
        """
        Pause remaining scheduled and active workflows.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        group_id : str
            UUID of the run group. Use the group_id returned by batch submission or the id from the run group list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicRunGroupAction

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.run_groups.pause_create(
            group_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(group_id, "group_id")

        resolved_config = self._get_resolved_config(
            self._pause_create_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/run-groups/{{group_id}}/pause/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("group_id", group_id)
            .add_error(401, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
            .serialize()
            .set_method("POST")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicRunGroupAction,
            (
                None
                if response in (b"", "")
                else (
                    PublicRunGroupAction.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicRunGroupAction, response)
                )
            ),
        )

    @cast_models
    def resume_create(
        self, group_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> PublicRunGroupAction:
        """
        Resume paused workflows while preserving their due times.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        group_id : str
            UUID of the run group. Use the group_id returned by batch submission or the id from the run group list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicRunGroupAction

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.run_groups.resume_create(
            group_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(group_id, "group_id")

        resolved_config = self._get_resolved_config(
            self._resume_create_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/run-groups/{{group_id}}/resume/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("group_id", group_id)
            .add_error(401, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(409, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
            .serialize()
            .set_method("POST")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicRunGroupAction,
            (
                None
                if response in (b"", "")
                else (
                    PublicRunGroupAction.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicRunGroupAction, response)
                )
            ),
        )

    @cast_models
    def rows_list(
        self,
        group_id: str,
        *,
        limit: Optional[int] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PaginatedPublicRunGroupRowList:
        """
        List accepted rows in batch order. Each entry maps the caller's row_id to a run_id. Use the run ID to retrieve current status, analysis or actions.

        Minimum key scope is **Read**.

        Parameters
        ----------
        group_id : str
            UUID of the run group. Use the group_id returned by batch submission or the id from the run group list.

        limit : typing.Optional[int]
            Number of results to return per page.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedPublicRunGroupRowList

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.run_groups.rows_list(
            group_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            limit=8,
            offset=9,
        )
        """

        Validator(str).validate(group_id, "group_id")
        Validator(int).is_optional().validate(limit, "limit")
        Validator(int).is_optional().validate(offset, "offset")

        resolved_config = self._get_resolved_config(
            self._rows_list_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/run-groups/{{group_id}}/rows/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("group_id", group_id)
            .add_query("limit", limit)
            .add_query("offset", offset)
            .add_error(401, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PaginatedPublicRunGroupRowList,
            (
                None
                if response in (b"", "")
                else (
                    PaginatedPublicRunGroupRowList.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PaginatedPublicRunGroupRowList, response)
                )
            ),
        )


class RawRunGroupsClient:
    """
    Raw-response client for RunGroupsClient.

    Each method delegates to the matching :class:`RunGroupsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: RunGroupsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        created_at_after: Optional[str] = SENTINEL,
        created_at_before: Optional[str] = SENTINEL,
        limit: Optional[int] = SENTINEL,
        metadata: Optional[str] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        ordering: Optional[List[RunGroupsListRequestOrdering]] = SENTINEL,
        search: Optional[str] = SENTINEL,
        status: Optional[RunGroupsListRequestStatus] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedPublicRunGroupList]:
        data = RunGroupsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "created_at_after": created_at_after,
                        "created_at_before": created_at_before,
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
        self, group_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicRunGroup]:
        data = RunGroupsClient.retrieve(
            self._client, group_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def cancel_create(
        self, group_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicRunGroupAction]:
        data = RunGroupsClient.cancel_create(
            self._client, group_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def metadata_partial_update(
        self,
        group_id: str,
        *,
        metadata: Optional[dict] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RunMetadataPatch]:
        data = RunGroupsClient.metadata_partial_update(
            self._client,
            group_id,
            **dict[str, Any](
                {k: v for k, v in {"metadata": metadata}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def pause_create(
        self, group_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicRunGroupAction]:
        data = RunGroupsClient.pause_create(
            self._client, group_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def resume_create(
        self, group_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicRunGroupAction]:
        data = RunGroupsClient.resume_create(
            self._client, group_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def rows_list(
        self,
        group_id: str,
        *,
        limit: Optional[int] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedPublicRunGroupRowList]:
        data = RunGroupsClient.rows_list(
            self._client,
            group_id,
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


class AsyncRunGroupsClient(RunGroupsClient):
    """
    Async wrapper for RunGroupsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawRunGroupsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawRunGroupsClient(self)

    def list(
        self,
        *,
        created_at_after: Optional[str] = SENTINEL,
        created_at_before: Optional[str] = SENTINEL,
        limit: Optional[int] = SENTINEL,
        metadata: Optional[str] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        ordering: Optional[List[RunGroupsListRequestOrdering]] = SENTINEL,
        search: Optional[str] = SENTINEL,
        status: Optional[RunGroupsListRequestStatus] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PaginatedPublicRunGroupList]:  # type: ignore[override]
        """
        Return batches in the organization, newest first by default. A recipient can match any member of a batch. Each matching batch still reports counts for all its members.

        Minimum key scope is **Read**.

        Parameters
        ----------
        created_at_after : typing.Optional[str]
            Include only groups created at or after this offset-bearing timestamp.

        created_at_before : typing.Optional[str]
            Include only groups created at or before this offset-bearing timestamp.

        limit : typing.Optional[int]
            Number of results to return per page.

        metadata : typing.Optional[str]
            URL-encoded JSON object for typed or nested matches. Every supplied value must be contained in saved metadata. Objects may have extra keys. Arrays may have extra elements, and element order and duplicates do not affect the match. A JSON string is distinct from a number, boolean or null. Send one metadata filter per request.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        ordering : typing.Optional[typing.Sequence[RunGroupsListRequestOrdering]]
            Ordering

            * `created_at` - Created at
            * `-created_at` - Created at (descending)
            * `name` - Name
            * `-name` - Name (descending)
            * `status` - Status
            * `-status` - Status (descending)

        search : typing.Optional[str]
            Exact batch UUID, or a case-insensitive substring of the batch name, its automation's current name or description, a recipient's email address, or a saved recipient contact's first or last name. Recipient phone numbers match digits with or without punctuation. Recipients come from scheduled or dispatched communication. A Read key can find a recipient even if the source input is masked in responses.

        status : typing.Optional[RunGroupsListRequestStatus]
            Rolled-up lifecycle status of the group's communication runs.

            * `pending` - Pending
            * `in_progress` - In progress
            * `paused` - Paused
            * `cancelling` - Cancelling
            * `cancelled` - Cancelled
            * `completed` - Completed

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedPublicRunGroupList

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi
        from tremi_sdk.types import RunGroupsListRequestStatus

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.run_groups.list(
                created_at_after="2023-07-20T21:03:51.582Z",
                created_at_before="2023-07-20T21:03:51.582Z",
                limit=0,
                metadata="{\\"source\\":{\\"system\\":\\"crm\\"},\\"tags\\":[\\"follow-up\\"],\\"reviewed\\":false}",
                offset=10,
                ordering=[
                    "-created_at"
                ],
                search="search",
                status="cancelled",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "created_at_after": created_at_after,
                        "created_at_before": created_at_before,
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
        self, group_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[PublicRunGroup]:  # type: ignore[override]
        """
        Read current group status, member counts, metadata and available controls.

        Minimum key scope is **Read**.

        Parameters
        ----------
        group_id : str
            UUID of the run group. Use the group_id returned by batch submission or the id from the run group list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicRunGroup

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.run_groups.retrieve(
                group_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().retrieve)(group_id, request_options=request_options)

    def cancel_create(
        self, group_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[PublicRunGroupAction]:  # type: ignore[override]
        """
        Request cancellation of eligible runs. Finished and otherwise ineligible runs remain unchanged.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        group_id : str
            UUID of the run group. Use the group_id returned by batch submission or the id from the run group list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicRunGroupAction

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.run_groups.cancel_create(
                group_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().cancel_create)(
            group_id, request_options=request_options
        )

    def metadata_partial_update(
        self,
        group_id: str,
        *,
        metadata: Optional[dict] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[RunMetadataPatch]:  # type: ignore[override]
        """
        Set caller-chosen metadata keys on this run group at any stage, including after completion. Each supplied value replaces its previous value in full. Omitted keys keep their values, and JSON null is stored as a value. Omitting metadata or sending an empty object returns the current metadata without changes.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        group_id : str
            UUID of the run group. Use the group_id returned by batch submission or the id from the run group list.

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
            await client.run_groups.metadata_partial_update(
                group_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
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
            group_id,
            **dict[str, Any](
                {k: v for k, v in {"metadata": metadata}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )

    def pause_create(
        self, group_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[PublicRunGroupAction]:  # type: ignore[override]
        """
        Pause remaining scheduled and active workflows.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        group_id : str
            UUID of the run group. Use the group_id returned by batch submission or the id from the run group list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicRunGroupAction

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.run_groups.pause_create(
                group_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().pause_create)(group_id, request_options=request_options)

    def resume_create(
        self, group_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[PublicRunGroupAction]:  # type: ignore[override]
        """
        Resume paused workflows while preserving their due times.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        group_id : str
            UUID of the run group. Use the group_id returned by batch submission or the id from the run group list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicRunGroupAction

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.run_groups.resume_create(
                group_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().resume_create)(
            group_id, request_options=request_options
        )

    def rows_list(
        self,
        group_id: str,
        *,
        limit: Optional[int] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PaginatedPublicRunGroupRowList]:  # type: ignore[override]
        """
        List accepted rows in batch order. Each entry maps the caller's row_id to a run_id. Use the run ID to retrieve current status, analysis or actions.

        Minimum key scope is **Read**.

        Parameters
        ----------
        group_id : str
            UUID of the run group. Use the group_id returned by batch submission or the id from the run group list.

        limit : typing.Optional[int]
            Number of results to return per page.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedPublicRunGroupRowList

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.run_groups.rows_list(
                group_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                limit=8,
                offset=9,
            )


        asyncio.run(main())
        """
        return to_async(super().rows_list)(
            group_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"limit": limit, "offset": offset}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawRunGroupsClient:
    """
    Async raw-response client for AsyncRunGroupsClient.
    """

    def __init__(self, client: AsyncRunGroupsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        created_at_after: Optional[str] = SENTINEL,
        created_at_before: Optional[str] = SENTINEL,
        limit: Optional[int] = SENTINEL,
        metadata: Optional[str] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        ordering: Optional[List[RunGroupsListRequestOrdering]] = SENTINEL,
        search: Optional[str] = SENTINEL,
        status: Optional[RunGroupsListRequestStatus] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedPublicRunGroupList]:
        data = await AsyncRunGroupsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "created_at_after": created_at_after,
                        "created_at_before": created_at_before,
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
        self, group_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicRunGroup]:
        data = await AsyncRunGroupsClient.retrieve(
            self._client, group_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def cancel_create(
        self, group_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicRunGroupAction]:
        data = await AsyncRunGroupsClient.cancel_create(
            self._client, group_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def metadata_partial_update(
        self,
        group_id: str,
        *,
        metadata: Optional[dict] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RunMetadataPatch]:
        data = await AsyncRunGroupsClient.metadata_partial_update(
            self._client,
            group_id,
            **dict[str, Any](
                {k: v for k, v in {"metadata": metadata}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def pause_create(
        self, group_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicRunGroupAction]:
        data = await AsyncRunGroupsClient.pause_create(
            self._client, group_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def resume_create(
        self, group_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicRunGroupAction]:
        data = await AsyncRunGroupsClient.resume_create(
            self._client, group_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def rows_list(
        self,
        group_id: str,
        *,
        limit: Optional[int] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedPublicRunGroupRowList]:
        data = await AsyncRunGroupsClient.rows_list(
            self._client,
            group_id,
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
