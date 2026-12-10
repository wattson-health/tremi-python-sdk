from typing import Any, Optional, cast as _typing_cast
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types import SyntheticSdkProbeResponse
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import TremiApiEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class ExampleClient(BaseService):
    """
    Fern-style resource client for ExampleClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._synthetic_sdk_probe_config: SdkConfig = {}

    def set_synthetic_sdk_probe_config(self, config: SdkConfig):
        """
        Sets method-level configuration for synthetic_sdk_probe.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._synthetic_sdk_probe_config = config
        return self

    @property
    def with_raw_response(self) -> "RawExampleClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawExampleClient(self)

    @cast_models
    def synthetic_sdk_probe(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> SyntheticSdkProbeResponse:
        """
        synthetic_sdk_probe

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyntheticSdkProbeResponse
            Synthetic success.

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.example.synthetic_sdk_probe()
        """

        resolved_config = self._get_resolved_config(
            self._synthetic_sdk_probe_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/__tremi_sdk_example__/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .serialize()
            .set_method("GET")
        )

        response, _, _ = self.send_request(serialized_request)
        return _typing_cast(
            SyntheticSdkProbeResponse,
            (
                None
                if response in (b"", "")
                else (
                    SyntheticSdkProbeResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(SyntheticSdkProbeResponse, response)
                )
            ),
        )


class RawExampleClient:
    """
    Raw-response client for ExampleClient.

    Each method delegates to the matching :class:`ExampleClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: ExampleClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def synthetic_sdk_probe(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[SyntheticSdkProbeResponse]:
        data = ExampleClient.synthetic_sdk_probe(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncExampleClient(ExampleClient):
    """
    Async wrapper for ExampleClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawExampleClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawExampleClient(self)

    def synthetic_sdk_probe(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[SyntheticSdkProbeResponse]:  # type: ignore[override]
        """
        synthetic_sdk_probe

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyntheticSdkProbeResponse
            Synthetic success.

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.example.synthetic_sdk_probe()


        asyncio.run(main())
        """
        return to_async(super().synthetic_sdk_probe)(request_options=request_options)


class AsyncRawExampleClient:
    """
    Async raw-response client for AsyncExampleClient.
    """

    def __init__(self, client: AsyncExampleClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def synthetic_sdk_probe(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[SyntheticSdkProbeResponse]:
        data = await AsyncExampleClient.synthetic_sdk_probe(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
