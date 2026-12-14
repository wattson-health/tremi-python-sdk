from typing import Any, Optional, cast as _typing_cast, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.pipedream_connect_token_create_forbidden_response import (
    PipedreamConnectTokenCreateForbiddenResponse_adapter,
)
from ..types.pipedream_connect_token_create_bad_request_response import (
    PipedreamConnectTokenCreateBadRequestResponse_adapter,
)
from ..types.pipedream_connect_sessions_retrieve_forbidden_response import (
    PipedreamConnectSessionsRetrieveForbiddenResponse_adapter,
)
from ..types.pipedream_apps_catalog_retrieve_forbidden_response import (
    PipedreamAppsCatalogRetrieveForbiddenResponse_adapter,
)
from ..types.pipedream_accounts_sync_create_forbidden_response import (
    PipedreamAccountsSyncCreateForbiddenResponse_adapter,
)
from ..types.pipedream_accounts_sync_create_bad_request_response import (
    PipedreamAccountsSyncCreateBadRequestResponse_adapter,
)
from ..types import (
    ApiErrorDetail,
    PipedreamAccountsSyncCreateBadRequestResponse,
    PipedreamAccountsSyncCreateForbiddenResponse,
    PipedreamAppCatalog,
    PipedreamAppsCatalogRetrieveForbiddenResponse,
    PipedreamConnectSessionsRetrieveForbiddenResponse,
    PipedreamConnectSessionStatus,
    PipedreamConnectTokenCreateBadRequestResponse,
    PipedreamConnectTokenCreateForbiddenResponse,
    PipedreamConnectTokenResult,
    PublicConnection,
    PublicPipedreamAccountSync,
    PublicPipedreamConnectTokenRequest,
)
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import TremiApiEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class PipedreamClient(BaseService):
    """
    Fern-style resource client for PipedreamClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._accounts_sync_create_config: SdkConfig = {}
        self._apps_catalog_retrieve_config: SdkConfig = {}
        self._connect_sessions_retrieve_config: SdkConfig = {}
        self._connect_token_create_config: SdkConfig = {}

    def set_accounts_sync_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for accounts_sync_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._accounts_sync_create_config = config
        return self

    def set_apps_catalog_retrieve_config(self, config: SdkConfig):
        """
        Sets method-level configuration for apps_catalog_retrieve.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._apps_catalog_retrieve_config = config
        return self

    def set_connect_sessions_retrieve_config(self, config: SdkConfig):
        """
        Sets method-level configuration for connect_sessions_retrieve.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._connect_sessions_retrieve_config = config
        return self

    def set_connect_token_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for connect_token_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._connect_token_create_config = config
        return self

    @property
    def with_raw_response(self) -> "RawPipedreamClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawPipedreamClient(self)

    @cast_models
    def accounts_sync_create(
        self,
        *,
        account_id: str,
        name: str,
        session_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> PublicConnection:
        """
        Complete a Connect session with an account verified in this organization. The call reuses the connection when Pipedream has already completed the session.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        account_id : str
            Provider-issued ID for the account authorized in this Connect session.

        name : str
            Optional Tremi display name for the verified connected account.

        session_id : str
            The session_id returned when the organization API key started Connect.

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
        client.pipedream.accounts_sync_create(
            account_id="account_id",
            name="name",
            session_id="66cfe747-9df2-424a-aa8a-ed95ae705e26",
        )
        """

        resolved_config = self._get_resolved_config(
            self._accounts_sync_create_config, request_options
        )

        request_body = PublicPipedreamAccountSync(
            account_id=account_id, name=name, session_id=session_id
        )
        Validator(PublicPipedreamAccountSync).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/pipedream/accounts/sync/",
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
    def apps_catalog_retrieve(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> PipedreamAppCatalog:
        """
        Browse the app catalog before starting a Connect session.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PipedreamAppCatalog

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.pipedream.apps_catalog_retrieve()
        """

        resolved_config = self._get_resolved_config(
            self._apps_catalog_retrieve_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/pipedream/apps/catalog/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_error(401, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PipedreamAppCatalog,
            (
                None
                if response in (b"", "")
                else (
                    PipedreamAppCatalog.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PipedreamAppCatalog, response)
                )
            ),
        )

    @cast_models
    def connect_sessions_retrieve(
        self, session_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> PipedreamConnectSessionStatus:
        """
        Read the status and resulting connection of a sign-in started by this key.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        session_id : str
            ID of the Pipedream Connect session created for this organization. Use it to check the outcome of the account connection flow.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PipedreamConnectSessionStatus

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.pipedream.connect_sessions_retrieve(
            session_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(session_id, "session_id")

        resolved_config = self._get_resolved_config(
            self._connect_sessions_retrieve_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/pipedream/connect-sessions/{{session_id}}/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("session_id", session_id)
            .add_error(401, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PipedreamConnectSessionStatus,
            (
                None
                if response in (b"", "")
                else (
                    PipedreamConnectSessionStatus.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PipedreamConnectSessionStatus, response)
                )
            ),
        )

    @cast_models
    def connect_token_create(
        self,
        *,
        app_key: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PipedreamConnectTokenResult:
        """
        Start a short-lived sign-in session. Open the returned Connect link for the person authorizing the app. Poll the session to retrieve the resulting connection.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        app_key : typing.Optional[str]
            Stable app identifier returned by the provider's app catalog.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PipedreamConnectTokenResult

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.pipedream.connect_token_create()
        """

        resolved_config = self._get_resolved_config(
            self._connect_token_create_config, request_options
        )

        request_body = PublicPipedreamConnectTokenRequest(
            **dict[str, Any](
                {k: v for k, v in {"app_key": app_key}.items() if v is not SENTINEL}
            )
        )
        Validator(PublicPipedreamConnectTokenRequest).is_optional().validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/pipedream/connect-token/",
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
            PipedreamConnectTokenResult,
            (
                None
                if response in (b"", "")
                else (
                    PipedreamConnectTokenResult.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PipedreamConnectTokenResult, response)
                )
            ),
        )


class RawPipedreamClient:
    """
    Raw-response client for PipedreamClient.

    Each method delegates to the matching :class:`PipedreamClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: PipedreamClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def accounts_sync_create(
        self,
        *,
        account_id: str,
        name: str,
        session_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicConnection]:
        data = PipedreamClient.accounts_sync_create(
            self._client,
            account_id=account_id,
            name=name,
            session_id=session_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def apps_catalog_retrieve(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PipedreamAppCatalog]:
        data = PipedreamClient.apps_catalog_retrieve(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def connect_sessions_retrieve(
        self, session_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PipedreamConnectSessionStatus]:
        data = PipedreamClient.connect_sessions_retrieve(
            self._client, session_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def connect_token_create(
        self,
        *,
        app_key: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PipedreamConnectTokenResult]:
        data = PipedreamClient.connect_token_create(
            self._client,
            **dict[str, Any](
                {k: v for k, v in {"app_key": app_key}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncPipedreamClient(PipedreamClient):
    """
    Async wrapper for PipedreamClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawPipedreamClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawPipedreamClient(self)

    def accounts_sync_create(
        self,
        *,
        account_id: str,
        name: str,
        session_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PublicConnection]:  # type: ignore[override]
        """
        Complete a Connect session with an account verified in this organization. The call reuses the connection when Pipedream has already completed the session.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        account_id : str
            Provider-issued ID for the account authorized in this Connect session.

        name : str
            Optional Tremi display name for the verified connected account.

        session_id : str
            The session_id returned when the organization API key started Connect.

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
            await client.pipedream.accounts_sync_create(
                account_id="account_id",
                name="name",
                session_id="66cfe747-9df2-424a-aa8a-ed95ae705e26",
            )


        asyncio.run(main())
        """
        return to_async(super().accounts_sync_create)(
            account_id=account_id,
            name=name,
            session_id=session_id,
            request_options=request_options,
        )

    def apps_catalog_retrieve(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[PipedreamAppCatalog]:  # type: ignore[override]
        """
        Browse the app catalog before starting a Connect session.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PipedreamAppCatalog

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pipedream.apps_catalog_retrieve()


        asyncio.run(main())
        """
        return to_async(super().apps_catalog_retrieve)(request_options=request_options)

    def connect_sessions_retrieve(
        self, session_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[PipedreamConnectSessionStatus]:  # type: ignore[override]
        """
        Read the status and resulting connection of a sign-in started by this key.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        session_id : str
            ID of the Pipedream Connect session created for this organization. Use it to check the outcome of the account connection flow.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PipedreamConnectSessionStatus

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pipedream.connect_sessions_retrieve(
                session_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().connect_sessions_retrieve)(
            session_id, request_options=request_options
        )

    def connect_token_create(
        self,
        *,
        app_key: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PipedreamConnectTokenResult]:  # type: ignore[override]
        """
        Start a short-lived sign-in session. Open the returned Connect link for the person authorizing the app. Poll the session to retrieve the resulting connection.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        app_key : typing.Optional[str]
            Stable app identifier returned by the provider's app catalog.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PipedreamConnectTokenResult

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.pipedream.connect_token_create()


        asyncio.run(main())
        """
        return to_async(super().connect_token_create)(
            **dict[str, Any](
                {k: v for k, v in {"app_key": app_key}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )


class AsyncRawPipedreamClient:
    """
    Async raw-response client for AsyncPipedreamClient.
    """

    def __init__(self, client: AsyncPipedreamClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def accounts_sync_create(
        self,
        *,
        account_id: str,
        name: str,
        session_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicConnection]:
        data = await AsyncPipedreamClient.accounts_sync_create(
            self._client,
            account_id=account_id,
            name=name,
            session_id=session_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def apps_catalog_retrieve(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PipedreamAppCatalog]:
        data = await AsyncPipedreamClient.apps_catalog_retrieve(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def connect_sessions_retrieve(
        self, session_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PipedreamConnectSessionStatus]:
        data = await AsyncPipedreamClient.connect_sessions_retrieve(
            self._client, session_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def connect_token_create(
        self,
        *,
        app_key: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PipedreamConnectTokenResult]:
        data = await AsyncPipedreamClient.connect_token_create(
            self._client,
            **dict[str, Any](
                {k: v for k, v in {"app_key": app_key}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
