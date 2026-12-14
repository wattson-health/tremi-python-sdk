from typing import Any, Optional, cast as _typing_cast, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types import ApiErrorDetail, PublicApiSuspensionError, PublicOrganization
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import TremiApiEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class OrganizationClient(BaseService):
    """
    Fern-style resource client for OrganizationClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._retrieve_config: SdkConfig = {}

    def set_retrieve_config(self, config: SdkConfig):
        """
        Sets method-level configuration for retrieve.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._retrieve_config = config
        return self

    @property
    def with_raw_response(self) -> "RawOrganizationClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawOrganizationClient(self)

    @cast_models
    def retrieve(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> PublicOrganization:
        """
        Read the organization selected by the supplied API key and confirm the key's scope and expiration. Use the canonical frontend URL to link to resources in this deployment. Call this endpoint when you need organization details, including after an `organization` event. Opening or reconnecting the event stream uses the API key alone.

        Minimum key scope is **Read**.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicOrganization

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.organization.retrieve()
        """

        resolved_config = self._get_resolved_config(
            self._retrieve_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/organization/",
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
            PublicOrganization,
            (
                None
                if response in (b"", "")
                else (
                    PublicOrganization.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicOrganization, response)
                )
            ),
        )


class RawOrganizationClient:
    """
    Raw-response client for OrganizationClient.

    Each method delegates to the matching :class:`OrganizationClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: OrganizationClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def retrieve(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicOrganization]:
        data = OrganizationClient.retrieve(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncOrganizationClient(OrganizationClient):
    """
    Async wrapper for OrganizationClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawOrganizationClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawOrganizationClient(self)

    def retrieve(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[PublicOrganization]:  # type: ignore[override]
        """
        Read the organization selected by the supplied API key and confirm the key's scope and expiration. Use the canonical frontend URL to link to resources in this deployment. Call this endpoint when you need organization details, including after an `organization` event. Opening or reconnecting the event stream uses the API key alone.

        Minimum key scope is **Read**.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicOrganization

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization.retrieve()


        asyncio.run(main())
        """
        return to_async(super().retrieve)(request_options=request_options)


class AsyncRawOrganizationClient:
    """
    Async raw-response client for AsyncOrganizationClient.
    """

    def __init__(self, client: AsyncOrganizationClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def retrieve(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicOrganization]:
        data = await AsyncOrganizationClient.retrieve(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
