from typing import Any, Optional, cast as _typing_cast, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types import ApiErrorDetail, PublicApiSuspensionError, PublicCommunicationRecord
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import TremiApiEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class CommunicationRecordsClient(BaseService):
    """
    Fern-style resource client for CommunicationRecordsClient.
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
    def with_raw_response(self) -> "RawCommunicationRecordsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawCommunicationRecordsClient(self)

    @cast_models
    def retrieve(
        self,
        communication_record_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> PublicCommunicationRecord:
        """
        Read one exact attempt, including earlier retries and standalone inbound communications. The channel determines whether content contains a call or chat transcript, SMS body, or email subject and bodies. Content is null until capture is available.

        Minimum key scope is **Read**.

        Parameters
        ----------
        communication_record_id : str
            UUID of this individual communication attempt. Use it to read the transcript or message content for that attempt.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicCommunicationRecord

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.communication_records.retrieve(
            communication_record_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(communication_record_id, "communication_record_id")

        resolved_config = self._get_resolved_config(
            self._retrieve_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/communication-records/{{communication_record_id}}/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("communication_record_id", communication_record_id)
            .add_error(401, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicCommunicationRecord,
            (
                None
                if response in (b"", "")
                else (
                    PublicCommunicationRecord.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicCommunicationRecord, response)
                )
            ),
        )


class RawCommunicationRecordsClient:
    """
    Raw-response client for CommunicationRecordsClient.

    Each method delegates to the matching :class:`CommunicationRecordsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: CommunicationRecordsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def retrieve(
        self,
        communication_record_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicCommunicationRecord]:
        data = CommunicationRecordsClient.retrieve(
            self._client, communication_record_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncCommunicationRecordsClient(CommunicationRecordsClient):
    """
    Async wrapper for CommunicationRecordsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawCommunicationRecordsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawCommunicationRecordsClient(self)

    def retrieve(
        self,
        communication_record_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PublicCommunicationRecord]:  # type: ignore[override]
        """
        Read one exact attempt, including earlier retries and standalone inbound communications. The channel determines whether content contains a call or chat transcript, SMS body, or email subject and bodies. Content is null until capture is available.

        Minimum key scope is **Read**.

        Parameters
        ----------
        communication_record_id : str
            UUID of this individual communication attempt. Use it to read the transcript or message content for that attempt.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicCommunicationRecord

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.communication_records.retrieve(
                communication_record_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().retrieve)(
            communication_record_id, request_options=request_options
        )


class AsyncRawCommunicationRecordsClient:
    """
    Async raw-response client for AsyncCommunicationRecordsClient.
    """

    def __init__(self, client: AsyncCommunicationRecordsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def retrieve(
        self,
        communication_record_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicCommunicationRecord]:
        data = await AsyncCommunicationRecordsClient.retrieve(
            self._client, communication_record_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
