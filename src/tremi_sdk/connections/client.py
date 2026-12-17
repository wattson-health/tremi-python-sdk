from typing import Any, Optional, cast as _typing_cast, List, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.connections_validate_create_forbidden_response import (
    ConnectionsValidateCreateForbiddenResponse_adapter,
)
from ..types.connections_validate_create_bad_request_response import (
    ConnectionsValidateCreateBadRequestResponse_adapter,
)
from ..types.connections_secret_update_forbidden_response import (
    ConnectionsSecretUpdateForbiddenResponse_adapter,
)
from ..types.connections_secret_update_bad_request_response import (
    ConnectionsSecretUpdateBadRequestResponse_adapter,
)
from ..types.connections_retrieve_forbidden_response import (
    ConnectionsRetrieveForbiddenResponse_adapter,
)
from ..types.connections_list_forbidden_response import (
    ConnectionsListForbiddenResponse_adapter,
)
from ..types.connections_list_bad_request_response import (
    ConnectionsListBadRequestResponse_adapter,
)
from ..types.connections_create_forbidden_response import (
    ConnectionsCreateForbiddenResponse_adapter,
)
from ..types.connections_create_bad_request_response import (
    ConnectionsCreateBadRequestResponse_adapter,
)
from ..types import (
    ApiErrorDetail,
    ConnectionsCreateBadRequestResponse,
    ConnectionsCreateForbiddenResponse,
    ConnectionsListBadRequestResponse,
    ConnectionsListForbiddenResponse,
    ConnectionsListRequestEnvironment,
    ConnectionsListRequestOrdering,
    ConnectionsListRequestProvider,
    ConnectionsListRequestStatus,
    ConnectionsRetrieveForbiddenResponse,
    ConnectionsSecretUpdateBadRequestResponse,
    ConnectionsSecretUpdateForbiddenResponse,
    ConnectionsValidateCreateBadRequestResponse,
    ConnectionsValidateCreateForbiddenResponse,
    EnvironmentEnum,
    NativeConnectionConfig,
    PaginatedPublicConnectionList,
    PublicConnection,
    PublicConnectionCreate,
    PublicConnectionCreateProviderEnum,
    PublicConnectionSecret,
)
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import TremiApiEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class ConnectionsClient(BaseService):
    """
    Fern-style resource client for ConnectionsClient.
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
        self._secret_update_config: SdkConfig = {}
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

    def set_secret_update_config(self, config: SdkConfig):
        """
        Sets method-level configuration for secret_update.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._secret_update_config = config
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
    def with_raw_response(self) -> "RawConnectionsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawConnectionsClient(self)

    @cast_models
    def list(
        self,
        *,
        environment: Optional[List[ConnectionsListRequestEnvironment]] = SENTINEL,
        id: Optional[str] = SENTINEL,
        include_archived: Optional[bool] = SENTINEL,
        limit: Optional[int] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        ordering: Optional[List[ConnectionsListRequestOrdering]] = SENTINEL,
        provider: Optional[List[ConnectionsListRequestProvider]] = SENTINEL,
        search: Optional[str] = SENTINEL,
        status: Optional[List[ConnectionsListRequestStatus]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PaginatedPublicConnectionList:
        """
        List this organization's provider accounts and their current connection states.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        environment : typing.Optional[typing.Sequence[ConnectionsListRequestEnvironment]]
            Environment in which this provider connection may execute.

            * `production` - Production
            * `test` - Test

        id : typing.Optional[str]
            Filter results to the record with this UUID.

        include_archived : typing.Optional[bool]
            Set to true to include archived resources in the results.

        limit : typing.Optional[int]
            Number of results to return per page.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        ordering : typing.Optional[typing.Sequence[ConnectionsListRequestOrdering]]
            Ordering

            * `created_at` - Created at
            * `-created_at` - Created at (descending)
            * `updated_at` - Updated at
            * `-updated_at` - Updated at (descending)
            * `name` - Name
            * `-name` - Name (descending)
            * `provider` - Provider
            * `-provider` - Provider (descending)
            * `status` - Status
            * `-status` - Status (descending)

        provider : typing.Optional[typing.Sequence[ConnectionsListRequestProvider]]
            Provider whose account or credentials this connection represents.

            * `autotask` - Autotask
            * `http` - HTTP request
            * `pipedream` - Pipedream
            * `retell` - Retell
            * `sendgrid` - SendGrid
            * `twilio` - Twilio

        search : typing.Optional[str]
            Search text used to match the relevant automation, group, or app names.

        status : typing.Optional[typing.Sequence[ConnectionsListRequestStatus]]
            Current authorization and provider-validation state.

            * `pending` - Pending
            * `active` - Active
            * `error` - Error
            * `disabled` - Disabled
            * `archived` - Archived

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedPublicConnectionList

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.connections.list(
            environment=[
                "production"
            ],
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            include_archived=False,
            limit=1,
            offset=6,
            ordering=[
                "-created_at"
            ],
            provider=[
                "autotask"
            ],
            search="search",
            status=[
                "active"
            ],
        )
        """

        Validator(ConnectionsListRequestEnvironment).is_array().is_optional().validate(
            environment, "environment"
        )
        Validator(str).is_optional().validate(id, "id")
        Validator(bool).is_optional().validate(include_archived, "include_archived")
        Validator(int).is_optional().validate(limit, "limit")
        Validator(int).is_optional().validate(offset, "offset")
        Validator(ConnectionsListRequestOrdering).is_array().is_optional().validate(
            ordering, "ordering"
        )
        Validator(ConnectionsListRequestProvider).is_array().is_optional().validate(
            provider, "provider"
        )
        Validator(str).is_optional().validate(search, "search")
        Validator(ConnectionsListRequestStatus).is_array().is_optional().validate(
            status, "status"
        )

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/connections/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_query("environment", environment)
            .add_query("id", id)
            .add_query("include_archived", include_archived)
            .add_query("limit", limit)
            .add_query("offset", offset)
            .add_query("ordering", ordering, explode=False)
            .add_query("provider", provider)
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
            PaginatedPublicConnectionList,
            (
                None
                if response in (b"", "")
                else (
                    PaginatedPublicConnectionList.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PaginatedPublicConnectionList, response)
                )
            ),
        )

    @cast_models
    def create(
        self,
        *,
        name: str,
        provider: PublicConnectionCreateProviderEnum,
        environment: Optional[EnvironmentEnum] = SENTINEL,
        external_account_id: Optional[str] = SENTINEL,
        external_app_key: Optional[str] = SENTINEL,
        config: Optional[NativeConnectionConfig] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PublicConnection:
        """
        Create a pending Autotask, HTTP, Retell, SendGrid, or Twilio connection. Supply provider metadata here and the credential through the secret endpoint. Authorize Pipedream accounts with a Connect link.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        name : str
            Organization-visible name distinguishing this provider account.

        provider : PublicConnectionCreateProviderEnum
            * `autotask` - Autotask
            * `http` - HTTP request
            * `retell` - Retell
            * `sendgrid` - SendGrid
            * `twilio` - Twilio

        environment : typing.Optional[EnvironmentEnum]
            * `production` - Production
            * `test` - Test

        external_account_id : typing.Optional[str]
            Supply the Account SID for Twilio or the API username for Autotask. Retell, SendGrid and HTTP can generate a local account identity when omitted.

        external_app_key : typing.Optional[str]
            For Autotask, supply the API user's integration tracking identifier. Set the secret through the connection credential endpoint.

        config : typing.Optional[NativeConnectionConfig]
            The provider determines which non-secret settings apply.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicConnection

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.connections.create(
            name="Service desk",
            provider="autotask",
            external_account_id="api@example.com",
            external_app_key="tracking-identifier",
            config={
                "api_root_url": "https://webservices.example.autotask.net/atservicesrest/",
                "api_config": {}
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = PublicConnectionCreate(
            name=name,
            provider=provider,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "environment": environment,
                        "external_account_id": external_account_id,
                        "external_app_key": external_app_key,
                        "config": config,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(PublicConnectionCreate).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/connections/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_error(401, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(415, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicConnection,
            (
                None
                if response in (b"", "")
                else (
                    PublicConnection.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicConnection, response)
                )
            ),
        )

    @cast_models
    def retrieve(
        self, connection_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> PublicConnection:
        """
        Read the provider, account identity, current validation state and any available webhook URL for this connection. Credentials are write-only.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        connection_id : str
            UUID of the organization connection returned by connection setup or the connections list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicConnection

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.connections.retrieve(
            connection_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(connection_id, "connection_id")

        resolved_config = self._get_resolved_config(
            self._retrieve_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/connections/{{connection_id}}/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("connection_id", connection_id)
            .add_error(401, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicConnection,
            (
                None
                if response in (b"", "")
                else (
                    PublicConnection.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicConnection, response)
                )
            ),
        )

    @cast_models
    def secret_update(
        self,
        connection_id: str,
        *,
        secret: str,
        request_options: Optional[RequestOptions] = None,
    ) -> PublicConnection:
        """
        Set a write-only credential on an existing native provider connection. Repeating the same value preserves the current validation. A different value requires revalidation. Archived connections must be restored first, and credentials in use cannot be replaced.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        connection_id : str
            UUID of the organization connection returned by connection setup or the connections list.

        secret : str
            Replacement credential obtained from the provider, such as a Twilio Auth Token or a SendGrid API key. This field is write-only. Sending the current value again preserves validation; changing it requires the connection to be validated again.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicConnection

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.connections.secret_update(
            connection_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            secret="secret",
        )
        """

        Validator(str).validate(connection_id, "connection_id")

        resolved_config = self._get_resolved_config(
            self._secret_update_config, request_options
        )

        request_body = PublicConnectionSecret(secret=secret)
        Validator(PublicConnectionSecret).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/connections/{{connection_id}}/secret/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("connection_id", connection_id)
            .add_error(401, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(415, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
            .serialize()
            .set_method("PUT")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicConnection,
            (
                None
                if response in (b"", "")
                else (
                    PublicConnection.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicConnection, response)
                )
            ),
        )

    @cast_models
    def validate_create(
        self, connection_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> PublicConnection:
        """
        Validate saved credentials and discover provider resources. Retell and Twilio validate their accounts and import eligible numbers. SendGrid imports verified senders. HTTP validates the local HTTPS origin and authentication configuration. Check the returned status and error code for the outcome.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        connection_id : str
            UUID of the organization connection returned by connection setup or the connections list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicConnection

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.connections.validate_create(
            connection_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(connection_id, "connection_id")

        resolved_config = self._get_resolved_config(
            self._validate_create_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/connections/{{connection_id}}/validate/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("connection_id", connection_id)
            .add_error(401, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
            .serialize()
            .set_method("POST")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicConnection,
            (
                None
                if response in (b"", "")
                else (
                    PublicConnection.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicConnection, response)
                )
            ),
        )


class RawConnectionsClient:
    """
    Raw-response client for ConnectionsClient.

    Each method delegates to the matching :class:`ConnectionsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: ConnectionsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        environment: Optional[List[ConnectionsListRequestEnvironment]] = SENTINEL,
        id: Optional[str] = SENTINEL,
        include_archived: Optional[bool] = SENTINEL,
        limit: Optional[int] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        ordering: Optional[List[ConnectionsListRequestOrdering]] = SENTINEL,
        provider: Optional[List[ConnectionsListRequestProvider]] = SENTINEL,
        search: Optional[str] = SENTINEL,
        status: Optional[List[ConnectionsListRequestStatus]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedPublicConnectionList]:
        data = ConnectionsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "environment": environment,
                        "id": id,
                        "include_archived": include_archived,
                        "limit": limit,
                        "offset": offset,
                        "ordering": ordering,
                        "provider": provider,
                        "search": search,
                        "status": status,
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
        provider: PublicConnectionCreateProviderEnum,
        environment: Optional[EnvironmentEnum] = SENTINEL,
        external_account_id: Optional[str] = SENTINEL,
        external_app_key: Optional[str] = SENTINEL,
        config: Optional[NativeConnectionConfig] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicConnection]:
        data = ConnectionsClient.create(
            self._client,
            name=name,
            provider=provider,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "environment": environment,
                        "external_account_id": external_account_id,
                        "external_app_key": external_app_key,
                        "config": config,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def retrieve(
        self, connection_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicConnection]:
        data = ConnectionsClient.retrieve(
            self._client, connection_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def secret_update(
        self,
        connection_id: str,
        *,
        secret: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicConnection]:
        data = ConnectionsClient.secret_update(
            self._client, connection_id, secret=secret, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def validate_create(
        self, connection_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicConnection]:
        data = ConnectionsClient.validate_create(
            self._client, connection_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncConnectionsClient(ConnectionsClient):
    """
    Async wrapper for ConnectionsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawConnectionsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawConnectionsClient(self)

    def list(
        self,
        *,
        environment: Optional[List[ConnectionsListRequestEnvironment]] = SENTINEL,
        id: Optional[str] = SENTINEL,
        include_archived: Optional[bool] = SENTINEL,
        limit: Optional[int] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        ordering: Optional[List[ConnectionsListRequestOrdering]] = SENTINEL,
        provider: Optional[List[ConnectionsListRequestProvider]] = SENTINEL,
        search: Optional[str] = SENTINEL,
        status: Optional[List[ConnectionsListRequestStatus]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PaginatedPublicConnectionList]:  # type: ignore[override]
        """
        List this organization's provider accounts and their current connection states.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        environment : typing.Optional[typing.Sequence[ConnectionsListRequestEnvironment]]
            Environment in which this provider connection may execute.

            * `production` - Production
            * `test` - Test

        id : typing.Optional[str]
            Filter results to the record with this UUID.

        include_archived : typing.Optional[bool]
            Set to true to include archived resources in the results.

        limit : typing.Optional[int]
            Number of results to return per page.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        ordering : typing.Optional[typing.Sequence[ConnectionsListRequestOrdering]]
            Ordering

            * `created_at` - Created at
            * `-created_at` - Created at (descending)
            * `updated_at` - Updated at
            * `-updated_at` - Updated at (descending)
            * `name` - Name
            * `-name` - Name (descending)
            * `provider` - Provider
            * `-provider` - Provider (descending)
            * `status` - Status
            * `-status` - Status (descending)

        provider : typing.Optional[typing.Sequence[ConnectionsListRequestProvider]]
            Provider whose account or credentials this connection represents.

            * `autotask` - Autotask
            * `http` - HTTP request
            * `pipedream` - Pipedream
            * `retell` - Retell
            * `sendgrid` - SendGrid
            * `twilio` - Twilio

        search : typing.Optional[str]
            Search text used to match the relevant automation, group, or app names.

        status : typing.Optional[typing.Sequence[ConnectionsListRequestStatus]]
            Current authorization and provider-validation state.

            * `pending` - Pending
            * `active` - Active
            * `error` - Error
            * `disabled` - Disabled
            * `archived` - Archived

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedPublicConnectionList

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.connections.list(
                environment=[
                    "production"
                ],
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                include_archived=False,
                limit=1,
                offset=6,
                ordering=[
                    "-created_at"
                ],
                provider=[
                    "autotask"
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
                        "environment": environment,
                        "id": id,
                        "include_archived": include_archived,
                        "limit": limit,
                        "offset": offset,
                        "ordering": ordering,
                        "provider": provider,
                        "search": search,
                        "status": status,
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
        provider: PublicConnectionCreateProviderEnum,
        environment: Optional[EnvironmentEnum] = SENTINEL,
        external_account_id: Optional[str] = SENTINEL,
        external_app_key: Optional[str] = SENTINEL,
        config: Optional[NativeConnectionConfig] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PublicConnection]:  # type: ignore[override]
        """
        Create a pending Autotask, HTTP, Retell, SendGrid, or Twilio connection. Supply provider metadata here and the credential through the secret endpoint. Authorize Pipedream accounts with a Connect link.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        name : str
            Organization-visible name distinguishing this provider account.

        provider : PublicConnectionCreateProviderEnum
            * `autotask` - Autotask
            * `http` - HTTP request
            * `retell` - Retell
            * `sendgrid` - SendGrid
            * `twilio` - Twilio

        environment : typing.Optional[EnvironmentEnum]
            * `production` - Production
            * `test` - Test

        external_account_id : typing.Optional[str]
            Supply the Account SID for Twilio or the API username for Autotask. Retell, SendGrid and HTTP can generate a local account identity when omitted.

        external_app_key : typing.Optional[str]
            For Autotask, supply the API user's integration tracking identifier. Set the secret through the connection credential endpoint.

        config : typing.Optional[NativeConnectionConfig]
            The provider determines which non-secret settings apply.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicConnection

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.connections.create(
                name="Service desk",
                provider="autotask",
                external_account_id="api@example.com",
                external_app_key="tracking-identifier",
                config={
                    "api_root_url": "https://webservices.example.autotask.net/atservicesrest/",
                    "api_config": {}
                },
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            name=name,
            provider=provider,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "environment": environment,
                        "external_account_id": external_account_id,
                        "external_app_key": external_app_key,
                        "config": config,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def retrieve(
        self, connection_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[PublicConnection]:  # type: ignore[override]
        """
        Read the provider, account identity, current validation state and any available webhook URL for this connection. Credentials are write-only.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        connection_id : str
            UUID of the organization connection returned by connection setup or the connections list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicConnection

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.connections.retrieve(
                connection_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().retrieve)(
            connection_id, request_options=request_options
        )

    def secret_update(
        self,
        connection_id: str,
        *,
        secret: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PublicConnection]:  # type: ignore[override]
        """
        Set a write-only credential on an existing native provider connection. Repeating the same value preserves the current validation. A different value requires revalidation. Archived connections must be restored first, and credentials in use cannot be replaced.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        connection_id : str
            UUID of the organization connection returned by connection setup or the connections list.

        secret : str
            Replacement credential obtained from the provider, such as a Twilio Auth Token or a SendGrid API key. This field is write-only. Sending the current value again preserves validation; changing it requires the connection to be validated again.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicConnection

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.connections.secret_update(
                connection_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                secret="secret",
            )


        asyncio.run(main())
        """
        return to_async(super().secret_update)(
            connection_id, secret=secret, request_options=request_options
        )

    def validate_create(
        self, connection_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[PublicConnection]:  # type: ignore[override]
        """
        Validate saved credentials and discover provider resources. Retell and Twilio validate their accounts and import eligible numbers. SendGrid imports verified senders. HTTP validates the local HTTPS origin and authentication configuration. Check the returned status and error code for the outcome.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        connection_id : str
            UUID of the organization connection returned by connection setup or the connections list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicConnection

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.connections.validate_create(
                connection_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().validate_create)(
            connection_id, request_options=request_options
        )


class AsyncRawConnectionsClient:
    """
    Async raw-response client for AsyncConnectionsClient.
    """

    def __init__(self, client: AsyncConnectionsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        environment: Optional[List[ConnectionsListRequestEnvironment]] = SENTINEL,
        id: Optional[str] = SENTINEL,
        include_archived: Optional[bool] = SENTINEL,
        limit: Optional[int] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        ordering: Optional[List[ConnectionsListRequestOrdering]] = SENTINEL,
        provider: Optional[List[ConnectionsListRequestProvider]] = SENTINEL,
        search: Optional[str] = SENTINEL,
        status: Optional[List[ConnectionsListRequestStatus]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedPublicConnectionList]:
        data = await AsyncConnectionsClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "environment": environment,
                        "id": id,
                        "include_archived": include_archived,
                        "limit": limit,
                        "offset": offset,
                        "ordering": ordering,
                        "provider": provider,
                        "search": search,
                        "status": status,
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
        provider: PublicConnectionCreateProviderEnum,
        environment: Optional[EnvironmentEnum] = SENTINEL,
        external_account_id: Optional[str] = SENTINEL,
        external_app_key: Optional[str] = SENTINEL,
        config: Optional[NativeConnectionConfig] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicConnection]:
        data = await AsyncConnectionsClient.create(
            self._client,
            name=name,
            provider=provider,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "environment": environment,
                        "external_account_id": external_account_id,
                        "external_app_key": external_app_key,
                        "config": config,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def retrieve(
        self, connection_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicConnection]:
        data = await AsyncConnectionsClient.retrieve(
            self._client, connection_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def secret_update(
        self,
        connection_id: str,
        *,
        secret: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicConnection]:
        data = await AsyncConnectionsClient.secret_update(
            self._client, connection_id, secret=secret, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def validate_create(
        self, connection_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicConnection]:
        data = await AsyncConnectionsClient.validate_create(
            self._client, connection_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
