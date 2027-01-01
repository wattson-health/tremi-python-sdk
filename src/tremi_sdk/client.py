import warnings
import requests
import logging
from typing import Any, Callable, Dict, Optional, TYPE_CHECKING, Union
from .net.environment import TremiApiEnvironment
from .services.utils.base_service import BaseService
from .net.sdk_config import SdkConfig
from typing import Awaitable
from .events import AsyncTremiEvents, TremiEvents
from ._environment import authorization_header, bearer_token

if TYPE_CHECKING:
    from .core.httpx_session import HttpxSessionLike
    from .actions.client import ActionsClient, AsyncActionsClient
    from .ai.client import AiClient, AsyncAiClient
    from .automations.client import AutomationsClient, AsyncAutomationsClient
    from .capabilities.client import CapabilitiesClient, AsyncCapabilitiesClient
    from .communication_records.client import (
        CommunicationRecordsClient,
        AsyncCommunicationRecordsClient,
    )
    from .configured_capabilities.client import (
        ConfiguredCapabilitiesClient,
        AsyncConfiguredCapabilitiesClient,
    )
    from .connections.client import ConnectionsClient, AsyncConnectionsClient
    from .organization.client import OrganizationClient, AsyncOrganizationClient
    from .pipedream.client import PipedreamClient, AsyncPipedreamClient
    from .recipes.client import RecipesClient, AsyncRecipesClient
    from .run_groups.client import RunGroupsClient, AsyncRunGroupsClient
    from .runs.client import RunsClient, AsyncRunsClient


class TremiApi(BaseService):
    """
    Main SDK client for TremiApi (Fern nested resource layout).
    Exposes each top-level resource as a lazy accessor (`client.<resource>.method(...)`),
    threads a single configured transport down to every nested resource client, and binds
    any ungrouped (root) endpoints directly.
    """

    def __init__(
        self,
        *,
        token: Optional[Union[str, Callable[[], str]]] = None,
        base_url: Union[TremiApiEnvironment, str, None] = None,
        environment: Optional[TremiApiEnvironment] = None,
        headers: Optional[Dict[str, str]] = None,
        timeout: Optional[float] = None,
        timeout_ms: Optional[int] = None,
        http_client: Optional[requests.Session] = None,
        httpx_client: Optional[Any] = None,
        follow_redirects: bool = True,
        logger: Optional[logging.Logger] = None,
        stream_reconnection_enabled: Optional[bool] = None,
        max_stream_reconnection_attempts: Optional[int] = None,
    ):
        """Initializes the TremiApi SDK client."""
        if environment is not None and base_url is None:
            base_url = environment
        _resolved_url = (
            base_url.value if isinstance(base_url, TremiApiEnvironment) else base_url
        )
        super().__init__(
            base_url=_resolved_url,
            http_client=http_client,
            follow_redirects=follow_redirects,
            logger=logger,
        )
        self._events = None
        self._actions: Any = None
        self._ai: Any = None
        self._automations: Any = None
        self._capabilities: Any = None
        self._communication_records: Any = None
        self._configured_capabilities: Any = None
        self._connections: Any = None
        self._organization: Any = None
        self._pipedream: Any = None
        self._recipes: Any = None
        self._run_groups: Any = None
        self._runs: Any = None
        self.set_access_token(token)
        if httpx_client is not None:
            from .core.httpx_session import HttpxSession

            self.set_http_client(HttpxSession(httpx_client))
        self._custom_headers = headers
        self._given_base_url = base_url if isinstance(base_url, str) else None
        if headers:
            self.set_config(
                {
                    **self._service_config,
                    "additional_headers": {
                        **(self._service_config.get("additional_headers") or {}),
                        **headers,
                    },
                }
            )
        if timeout_ms is not None:
            warnings.warn(
                "`timeout_ms` is deprecated; use `timeout` (in seconds) instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            timeout = timeout_ms / 1000 if timeout is None else timeout
        if timeout is None:
            timeout = 60
        self.set_timeout(timeout)
        if stream_reconnection_enabled is not None:
            self.set_config(
                {
                    **self._service_config,
                    "stream_reconnection_enabled": stream_reconnection_enabled,
                }
            )
        if max_stream_reconnection_attempts is not None:
            self.set_config(
                {
                    **self._service_config,
                    "max_stream_reconnection_attempts": max_stream_reconnection_attempts,
                }
            )

    def set_base_url(self, base_url: Union[TremiApiEnvironment, str]):
        """
        Sets the base URL for the whole SDK, including every resource client already built.

        Resource clients are built lazily and cached holding a COPY of the root's base URL, so the
        inherited setter -- which only rebinds the receiver -- left an already-materialised child
        routing to the old host. Switching environment after one call had built a child kept
        sending that child's requests to the previous server, silently and with no error. Each
        child forwards to its own sub-resources in turn.

        :param base_url: The base URL to be set, as a string or an TremiApiEnvironment enum member.
        :return: The SDK instance.
        """
        super().set_base_url(base_url)
        if self._actions is not None:
            self._actions.set_base_url(base_url)
        if self._ai is not None:
            self._ai.set_base_url(base_url)
        if self._automations is not None:
            self._automations.set_base_url(base_url)
        if self._capabilities is not None:
            self._capabilities.set_base_url(base_url)
        if self._communication_records is not None:
            self._communication_records.set_base_url(base_url)
        if self._configured_capabilities is not None:
            self._configured_capabilities.set_base_url(base_url)
        if self._connections is not None:
            self._connections.set_base_url(base_url)
        if self._organization is not None:
            self._organization.set_base_url(base_url)
        if self._pipedream is not None:
            self._pipedream.set_base_url(base_url)
        if self._recipes is not None:
            self._recipes.set_base_url(base_url)
        if self._run_groups is not None:
            self._run_groups.set_base_url(base_url)
        if self._runs is not None:
            self._runs.set_base_url(base_url)

        return self

    def set_config(self, config: SdkConfig):
        """
        Sets service-level configuration for the whole SDK, including every resource client
        already built.

        Resource clients are built lazily and cached holding a reference to the root's config, and
        both this setter and `set_retry` REBIND `_service_config` rather than mutating it -- so a
        caller who touched a resource before reconfiguring the root got a silently stale child.
        The root wins: last writer overwrites, the same rule `set_base_url` and `set_timeout`
        follow, which keeps the root and its resources in exact agreement. Narrower scopes are
        untouched, because method-level config (`set_<method>_config`) and per-call
        `request_options` live in their own attributes and are never overwritten by this. Each
        child forwards to its own sub-resources in turn.

        :param SdkConfig config: Configuration dictionary to override SDK-level defaults.
        :return: The SDK instance.
        """
        super().set_config(config)
        if self._actions is not None:
            self._actions.set_config(config)
        if self._ai is not None:
            self._ai.set_config(config)
        if self._automations is not None:
            self._automations.set_config(config)
        if self._capabilities is not None:
            self._capabilities.set_config(config)
        if self._communication_records is not None:
            self._communication_records.set_config(config)
        if self._configured_capabilities is not None:
            self._configured_capabilities.set_config(config)
        if self._connections is not None:
            self._connections.set_config(config)
        if self._organization is not None:
            self._organization.set_config(config)
        if self._pipedream is not None:
            self._pipedream.set_config(config)
        if self._recipes is not None:
            self._recipes.set_config(config)
        if self._run_groups is not None:
            self._run_groups.set_config(config)
        if self._runs is not None:
            self._runs.set_config(config)

        return self

    def set_timeout(self, timeout: float):
        """
        Sets the timeout for the whole SDK, including every resource client already built.

        Resource clients are built lazily and cached with a COPY of the root's timeout baked into
        their request handler, so the inherited setter -- which only rebinds the receiver and
        rebuilds the receiver's handler -- left an already-materialised child on the old timeout.

        :param float timeout: The timeout (in seconds) to be set.
        :return: The SDK instance.
        """
        super().set_timeout(timeout)
        if self._actions is not None:
            self._actions.set_timeout(timeout)
        if self._ai is not None:
            self._ai.set_timeout(timeout)
        if self._automations is not None:
            self._automations.set_timeout(timeout)
        if self._capabilities is not None:
            self._capabilities.set_timeout(timeout)
        if self._communication_records is not None:
            self._communication_records.set_timeout(timeout)
        if self._configured_capabilities is not None:
            self._configured_capabilities.set_timeout(timeout)
        if self._connections is not None:
            self._connections.set_timeout(timeout)
        if self._organization is not None:
            self._organization.set_timeout(timeout)
        if self._pipedream is not None:
            self._pipedream.set_timeout(timeout)
        if self._recipes is not None:
            self._recipes.set_timeout(timeout)
        if self._run_groups is not None:
            self._run_groups.set_timeout(timeout)
        if self._runs is not None:
            self._runs.set_timeout(timeout)

        return self

    def set_http_client(self, http_client: Optional["HttpxSessionLike"]):
        """
        Sets a custom HTTP client for the whole SDK, including every resource client already
        built.

        Resource clients are built lazily and cached with a COPY of the root's http_client baked
        into their request handler, so the inherited setter -- which only rebinds the receiver and
        rebuilds the receiver's handler -- left an already-materialised child on the old client.

        :param http_client: A requests.Session-compatible client, used as-is. Pass None to fall
            back to the module-level requests API.
        :return: The SDK instance.
        """
        super().set_http_client(http_client)
        if self._actions is not None:
            self._actions.set_http_client(http_client)
        if self._ai is not None:
            self._ai.set_http_client(http_client)
        if self._automations is not None:
            self._automations.set_http_client(http_client)
        if self._capabilities is not None:
            self._capabilities.set_http_client(http_client)
        if self._communication_records is not None:
            self._communication_records.set_http_client(http_client)
        if self._configured_capabilities is not None:
            self._configured_capabilities.set_http_client(http_client)
        if self._connections is not None:
            self._connections.set_http_client(http_client)
        if self._organization is not None:
            self._organization.set_http_client(http_client)
        if self._pipedream is not None:
            self._pipedream.set_http_client(http_client)
        if self._recipes is not None:
            self._recipes.set_http_client(http_client)
        if self._run_groups is not None:
            self._run_groups.set_http_client(http_client)
        if self._runs is not None:
            self._runs.set_http_client(http_client)

        return self

    def set_follow_redirects(self, follow_redirects: bool):
        """
        Sets whether HTTP redirects (3xx responses) are followed automatically, for the whole
        SDK, including every resource client already built.

        :param bool follow_redirects: False to return a 3xx response as-is instead of following it.
        :return: The SDK instance.
        """
        super().set_follow_redirects(follow_redirects)
        if self._actions is not None:
            self._actions.set_follow_redirects(follow_redirects)
        if self._ai is not None:
            self._ai.set_follow_redirects(follow_redirects)
        if self._automations is not None:
            self._automations.set_follow_redirects(follow_redirects)
        if self._capabilities is not None:
            self._capabilities.set_follow_redirects(follow_redirects)
        if self._communication_records is not None:
            self._communication_records.set_follow_redirects(follow_redirects)
        if self._configured_capabilities is not None:
            self._configured_capabilities.set_follow_redirects(follow_redirects)
        if self._connections is not None:
            self._connections.set_follow_redirects(follow_redirects)
        if self._organization is not None:
            self._organization.set_follow_redirects(follow_redirects)
        if self._pipedream is not None:
            self._pipedream.set_follow_redirects(follow_redirects)
        if self._recipes is not None:
            self._recipes.set_follow_redirects(follow_redirects)
        if self._run_groups is not None:
            self._run_groups.set_follow_redirects(follow_redirects)
        if self._runs is not None:
            self._runs.set_follow_redirects(follow_redirects)

        return self

    def set_logging(self, logger: Optional[logging.Logger]):
        """
        Sets the logger requests/responses are written to, for the whole SDK, including every
        resource client already built.

        :param logger: A standard library logger. Pass None (the default) to disable logging.
            Authorization and Cookie header values are always redacted from logged output.
        :return: The SDK instance.
        """
        super().set_logging(logger)
        if self._actions is not None:
            self._actions.set_logging(logger)
        if self._ai is not None:
            self._ai.set_logging(logger)
        if self._automations is not None:
            self._automations.set_logging(logger)
        if self._capabilities is not None:
            self._capabilities.set_logging(logger)
        if self._communication_records is not None:
            self._communication_records.set_logging(logger)
        if self._configured_capabilities is not None:
            self._configured_capabilities.set_logging(logger)
        if self._connections is not None:
            self._connections.set_logging(logger)
        if self._organization is not None:
            self._organization.set_logging(logger)
        if self._pipedream is not None:
            self._pipedream.set_logging(logger)
        if self._recipes is not None:
            self._recipes.set_logging(logger)
        if self._run_groups is not None:
            self._run_groups.set_logging(logger)
        if self._runs is not None:
            self._runs.set_logging(logger)

        return self

    def set_access_token(self, access_token: Optional[Union[str, Callable[[], str]]]):
        """
        Sets the access token for the whole SDK, including every resource client already built.

        A child is constructed with a COPY of the root's default headers and is then cached, so
        the inherited setter -- which only mutates the receiver's own headers -- left an
        already-materialised child on the old token. Each child forwards to its own sub-resources
        in turn.

        :param access_token: The access token to be set.
        :return: The SDK instance.
        """
        super().set_access_token(access_token)
        if self._actions is not None:
            self._actions.set_access_token(access_token)
        if self._ai is not None:
            self._ai.set_access_token(access_token)
        if self._automations is not None:
            self._automations.set_access_token(access_token)
        if self._capabilities is not None:
            self._capabilities.set_access_token(access_token)
        if self._communication_records is not None:
            self._communication_records.set_access_token(access_token)
        if self._configured_capabilities is not None:
            self._configured_capabilities.set_access_token(access_token)
        if self._connections is not None:
            self._connections.set_access_token(access_token)
        if self._organization is not None:
            self._organization.set_access_token(access_token)
        if self._pipedream is not None:
            self._pipedream.set_access_token(access_token)
        if self._recipes is not None:
            self._recipes.set_access_token(access_token)
        if self._run_groups is not None:
            self._run_groups.set_access_token(access_token)
        if self._runs is not None:
            self._runs.set_access_token(access_token)

        return self

    @property
    def events(self) -> TremiEvents:
        """Lazily expose this client's shared events socket."""
        if self._events is None:
            self._events = TremiEvents(self._events_base_url, self._events_token)
        return self._events

    def _events_base_url(self) -> Optional[str]:
        """Select any explicit base URL using the same policy as REST."""
        return self._resolve_base_url(self._service_config)

    def _events_token(self):
        """Use the REST token and await async suppliers in the socket loop."""
        authorization = authorization_header(self._service_config.get("additional_headers") or {})
        if authorization is not None:
            return bearer_token(authorization)
        token = self.get_access_token(self._service_config).token_value
        return token() if callable(token) else token

    @property
    def actions(self) -> "ActionsClient":
        """Lazily construct and return the actions resource client."""
        if self._actions is None:
            from .actions.client import ActionsClient

            _child = ActionsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._actions = _child
        return self._actions

    @property
    def ai(self) -> "AiClient":
        """Lazily construct and return the ai resource client."""
        if self._ai is None:
            from .ai.client import AiClient

            _child = AiClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._ai = _child
        return self._ai

    @property
    def automations(self) -> "AutomationsClient":
        """Lazily construct and return the automations resource client."""
        if self._automations is None:
            from .automations.client import AutomationsClient

            _child = AutomationsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._automations = _child
        return self._automations

    @property
    def capabilities(self) -> "CapabilitiesClient":
        """Lazily construct and return the capabilities resource client."""
        if self._capabilities is None:
            from .capabilities.client import CapabilitiesClient

            _child = CapabilitiesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._capabilities = _child
        return self._capabilities

    @property
    def communication_records(self) -> "CommunicationRecordsClient":
        """Lazily construct and return the communication_records resource client."""
        if self._communication_records is None:
            from .communication_records.client import CommunicationRecordsClient

            _child = CommunicationRecordsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._communication_records = _child
        return self._communication_records

    @property
    def configured_capabilities(self) -> "ConfiguredCapabilitiesClient":
        """Lazily construct and return the configured_capabilities resource client."""
        if self._configured_capabilities is None:
            from .configured_capabilities.client import ConfiguredCapabilitiesClient

            _child = ConfiguredCapabilitiesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._configured_capabilities = _child
        return self._configured_capabilities

    @property
    def connections(self) -> "ConnectionsClient":
        """Lazily construct and return the connections resource client."""
        if self._connections is None:
            from .connections.client import ConnectionsClient

            _child = ConnectionsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._connections = _child
        return self._connections

    @property
    def organization(self) -> "OrganizationClient":
        """Lazily construct and return the organization resource client."""
        if self._organization is None:
            from .organization.client import OrganizationClient

            _child = OrganizationClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._organization = _child
        return self._organization

    @property
    def pipedream(self) -> "PipedreamClient":
        """Lazily construct and return the pipedream resource client."""
        if self._pipedream is None:
            from .pipedream.client import PipedreamClient

            _child = PipedreamClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._pipedream = _child
        return self._pipedream

    @property
    def recipes(self) -> "RecipesClient":
        """Lazily construct and return the recipes resource client."""
        if self._recipes is None:
            from .recipes.client import RecipesClient

            _child = RecipesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._recipes = _child
        return self._recipes

    @property
    def run_groups(self) -> "RunGroupsClient":
        """Lazily construct and return the run_groups resource client."""
        if self._run_groups is None:
            from .run_groups.client import RunGroupsClient

            _child = RunGroupsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._run_groups = _child
        return self._run_groups

    @property
    def runs(self) -> "RunsClient":
        """Lazily construct and return the runs resource client."""
        if self._runs is None:
            from .runs.client import RunsClient

            _child = RunsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._runs = _child
        return self._runs

    @property
    def with_raw_response(self) -> "RawTremiApi":
        """
        Returns a raw-response client whose methods mirror this client's ROOT endpoints but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of the bare
        deserialized body. Resource clients expose their own `with_raw_response`.
        """
        return RawTremiApi(self)


class RawTremiApi:
    """
    Raw-response client for TremiApi's root endpoints.

    Each method delegates to the matching :class:`TremiApi` method and wraps the result in an
    ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and ``.headers``.
    A fully-grouped spec binds nothing to the root, so this is then a bare shell and the endpoints
    are reached through each resource client's own raw client.
    """

    def __init__(self, client: TremiApi):
        self._client = client


class AsyncTremiApi(TremiApi):
    """
    Async SDK client for TremiApi. Mirrors the sync client with awaitable endpoints and async
    resource accessors.
    """

    def __init__(
        self,
        *,
        token: Optional[Union[str, Callable[[], str]]] = None,
        base_url: Union[TremiApiEnvironment, str, None] = None,
        environment: Optional[TremiApiEnvironment] = None,
        headers: Optional[Dict[str, str]] = None,
        timeout: Optional[float] = None,
        timeout_ms: Optional[int] = None,
        http_client: Optional[requests.Session] = None,
        httpx_client: Optional[Any] = None,
        follow_redirects: bool = True,
        logger: Optional[logging.Logger] = None,
        stream_reconnection_enabled: Optional[bool] = None,
        max_stream_reconnection_attempts: Optional[int] = None,
        async_token: Optional[Callable[[], Awaitable[str]]] = None,
    ):
        """Initializes the async client; ``async_token`` is an async token supplier, used when ``token`` is unset."""
        if async_token is not None and token is None:
            token = async_token
        super().__init__(
            token=token,
            base_url=base_url,
            environment=environment,
            headers=headers,
            timeout=timeout,
            timeout_ms=timeout_ms,
            http_client=http_client,
            httpx_client=httpx_client,
            follow_redirects=follow_redirects,
            logger=logger,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
        )

    @property
    def events(self) -> AsyncTremiEvents:
        """Lazily expose this async client's shared events socket."""
        if self._events is None:
            self._events = AsyncTremiEvents(self._events_base_url, self._events_token)
        return self._events

    @property
    def actions(self) -> "AsyncActionsClient":
        """Lazily construct and return the async actions resource client."""
        if self._actions is None:
            from .actions.client import AsyncActionsClient

            _child = AsyncActionsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._actions = _child
        return self._actions

    @property
    def ai(self) -> "AsyncAiClient":
        """Lazily construct and return the async ai resource client."""
        if self._ai is None:
            from .ai.client import AsyncAiClient

            _child = AsyncAiClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._ai = _child
        return self._ai

    @property
    def automations(self) -> "AsyncAutomationsClient":
        """Lazily construct and return the async automations resource client."""
        if self._automations is None:
            from .automations.client import AsyncAutomationsClient

            _child = AsyncAutomationsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._automations = _child
        return self._automations

    @property
    def capabilities(self) -> "AsyncCapabilitiesClient":
        """Lazily construct and return the async capabilities resource client."""
        if self._capabilities is None:
            from .capabilities.client import AsyncCapabilitiesClient

            _child = AsyncCapabilitiesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._capabilities = _child
        return self._capabilities

    @property
    def communication_records(self) -> "AsyncCommunicationRecordsClient":
        """Lazily construct and return the async communication_records resource client."""
        if self._communication_records is None:
            from .communication_records.client import AsyncCommunicationRecordsClient

            _child = AsyncCommunicationRecordsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._communication_records = _child
        return self._communication_records

    @property
    def configured_capabilities(self) -> "AsyncConfiguredCapabilitiesClient":
        """Lazily construct and return the async configured_capabilities resource client."""
        if self._configured_capabilities is None:
            from .configured_capabilities.client import (
                AsyncConfiguredCapabilitiesClient,
            )

            _child = AsyncConfiguredCapabilitiesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._configured_capabilities = _child
        return self._configured_capabilities

    @property
    def connections(self) -> "AsyncConnectionsClient":
        """Lazily construct and return the async connections resource client."""
        if self._connections is None:
            from .connections.client import AsyncConnectionsClient

            _child = AsyncConnectionsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._connections = _child
        return self._connections

    @property
    def organization(self) -> "AsyncOrganizationClient":
        """Lazily construct and return the async organization resource client."""
        if self._organization is None:
            from .organization.client import AsyncOrganizationClient

            _child = AsyncOrganizationClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._organization = _child
        return self._organization

    @property
    def pipedream(self) -> "AsyncPipedreamClient":
        """Lazily construct and return the async pipedream resource client."""
        if self._pipedream is None:
            from .pipedream.client import AsyncPipedreamClient

            _child = AsyncPipedreamClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._pipedream = _child
        return self._pipedream

    @property
    def recipes(self) -> "AsyncRecipesClient":
        """Lazily construct and return the async recipes resource client."""
        if self._recipes is None:
            from .recipes.client import AsyncRecipesClient

            _child = AsyncRecipesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._recipes = _child
        return self._recipes

    @property
    def run_groups(self) -> "AsyncRunGroupsClient":
        """Lazily construct and return the async run_groups resource client."""
        if self._run_groups is None:
            from .run_groups.client import AsyncRunGroupsClient

            _child = AsyncRunGroupsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._run_groups = _child
        return self._run_groups

    @property
    def runs(self) -> "AsyncRunsClient":
        """Lazily construct and return the async runs resource client."""
        if self._runs is None:
            from .runs.client import AsyncRunsClient

            _child = AsyncRunsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._runs = _child
        return self._runs

    @property
    def with_raw_response(self) -> "AsyncRawTremiApi":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this client's ROOT endpoints but
        return ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawTremiApi(self)


class AsyncRawTremiApi:
    """
    Async raw-response client for AsyncTremiApi's root endpoints.
    """

    def __init__(self, client: AsyncTremiApi):
        self._client = client
