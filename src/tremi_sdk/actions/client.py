from typing import Any, Optional, cast as _typing_cast, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.actions_skip_create_forbidden_response import (
    ActionsSkipCreateForbiddenResponse_adapter,
)
from ..types.actions_resume_create_forbidden_response import (
    ActionsResumeCreateForbiddenResponse_adapter,
)
from ..types.actions_resume_create_bad_request_response import (
    ActionsResumeCreateBadRequestResponse_adapter,
)
from ..types.actions_rerun_create_forbidden_response import (
    ActionsRerunCreateForbiddenResponse_adapter,
)
from ..types.actions_rerun_create_bad_request_response import (
    ActionsRerunCreateBadRequestResponse_adapter,
)
from ..types import (
    ActionReplacementError,
    ActionSkipRequest,
    ActionsRerunCreateBadRequestResponse,
    ActionsRerunCreateForbiddenResponse,
    ActionsRerunCreateRequest,
    ActionsRerunCreateServiceUnavailableResponse,
    ActionsResumeCreateBadRequestResponse,
    ActionsResumeCreateForbiddenResponse,
    ActionsSkipCreateForbiddenResponse,
    ApiErrorDetail,
    PublicActionExecution,
    PublicActionSkipContext,
    PublicApiSuspensionError,
    StrategyActionExecutionResumeRequest,
)
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import TremiApiEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class ActionsClient(BaseService):
    """
    Fern-style resource client for ActionsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._retrieve_config: SdkConfig = {}
        self._rerun_create_config: SdkConfig = {}
        self._resume_create_config: SdkConfig = {}
        self._skip_retrieve_config: SdkConfig = {}
        self._skip_create_config: SdkConfig = {}

    def set_retrieve_config(self, config: SdkConfig):
        """
        Sets method-level configuration for retrieve.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._retrieve_config = config
        return self

    def set_rerun_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for rerun_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._rerun_create_config = config
        return self

    def set_resume_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for resume_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._resume_create_config = config
        return self

    def set_skip_retrieve_config(self, config: SdkConfig):
        """
        Sets method-level configuration for skip_retrieve.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._skip_retrieve_config = config
        return self

    def set_skip_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for skip_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._skip_create_config = config
        return self

    @property
    def with_raw_response(self) -> "RawActionsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawActionsClient(self)

    @cast_models
    def retrieve(
        self, action_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> PublicActionExecution:
        """
        Retrieve one redacted manual or completion-action execution.

        Minimum key scope is **Read**.

        Parameters
        ----------
        action_id : str
            UUID of a specific action execution. Obtain it from the action list for the run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicActionExecution

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.actions.retrieve(
            action_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(action_id, "action_id")

        resolved_config = self._get_resolved_config(
            self._retrieve_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/actions/{{action_id}}/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("action_id", action_id)
            .add_error(401, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicActionExecution,
            (
                None
                if response in (b"", "")
                else (
                    PublicActionExecution.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicActionExecution, response)
                )
            ),
        )

    @cast_models
    def rerun_create(
        self, action_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> PublicActionExecution:
        """
        Deliberately replay one eligible action with no body or an empty object. Each accepted replay can repeat the external effect.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        action_id : str
            UUID of a specific action execution. Obtain it from the action list for the run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicActionExecution
            The newly created replay.

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.actions.rerun_create(
            action_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(action_id, "action_id")

        resolved_config = self._get_resolved_config(
            self._rerun_create_config, request_options
        )

        request_body = ActionsRerunCreateRequest()
        Validator(ActionsRerunCreateRequest).is_optional().validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/actions/{{action_id}}/rerun/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("action_id", action_id)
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
            PublicActionExecution,
            (
                None
                if response in (b"", "")
                else (
                    PublicActionExecution.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicActionExecution, response)
                )
            ),
        )

    @cast_models
    def resume_create(
        self,
        action_id: str,
        *,
        suspension_paused_at: str,
        request_options: Optional[RequestOptions] = None,
    ) -> PublicActionExecution:
        """
        After organization reinstatement, continue the original action using its saved request and schedule. Send its exact suspension pause timestamp. Repeating the same request returns the original execution. A separate credit hold continues to apply.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        action_id : str
            UUID of a specific action execution. Obtain it from the action list for the run.

        suspension_paused_at : str
            The exact pause timestamp returned by Get an action execution.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicActionExecution
            The existing execution after resume.

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.actions.resume_create(
            action_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            suspension_paused_at="2026-12-12T09:03:00.987654Z",
        )
        """

        Validator(str).validate(action_id, "action_id")

        resolved_config = self._get_resolved_config(
            self._resume_create_config, request_options
        )

        request_body = StrategyActionExecutionResumeRequest(
            suspension_paused_at=suspension_paused_at
        )
        Validator(StrategyActionExecutionResumeRequest).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/actions/{{action_id}}/resume/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("action_id", action_id)
            .add_error(401, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(409, ApiErrorDetail)
            .add_error(415, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicActionExecution,
            (
                None
                if response in (b"", "")
                else (
                    PublicActionExecution.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicActionExecution, response)
                )
            ),
        )

    @cast_models
    def skip_retrieve(
        self, action_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> PublicActionSkipContext:
        """
        Describe frozen dependent paths without contacting any external provider.

        Minimum key scope is **Read**.

        Parameters
        ----------
        action_id : str
            UUID of a specific action execution. Obtain it from the action list for the run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicActionSkipContext

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.actions.skip_retrieve(
            action_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(action_id, "action_id")

        resolved_config = self._get_resolved_config(
            self._skip_retrieve_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/actions/{{action_id}}/skip/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("action_id", action_id)
            .add_error(401, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicActionSkipContext,
            (
                None
                if response in (b"", "")
                else (
                    PublicActionSkipContext.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicActionSkipContext, response)
                )
            ),
        )

    @cast_models
    def skip_create(
        self,
        action_id: str,
        *,
        analysis_revision: int,
        acknowledgment_revision: int,
        observed_action_version: str,
        replacement_result: Union[dict, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PublicActionExecution:
        """
        Skip and continue only the eligible original chain, never independent work.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        action_id : str
            UUID of a specific action execution. Obtain it from the action list for the run.

        analysis_revision : int
            Revision of the visible analysis. Send the current revision with a correction to avoid overwriting later changes.

        acknowledgment_revision : int
            Revision of the run's review acknowledgment. Send the value from the current analysis to protect against stale edits and actions.

        observed_action_version : str
            Current action evidence token from the action detail. Send it to reject commands based on old evidence.

        replacement_result : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Result to record when the action is skipped or handled by the caller.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicActionExecution

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.actions.skip_create(
            action_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            analysis_revision=5,
            acknowledgment_revision=10,
            observed_action_version="observed_action_version",
        )
        """

        Validator(str).validate(action_id, "action_id")

        resolved_config = self._get_resolved_config(
            self._skip_create_config, request_options
        )

        request_body = ActionSkipRequest(
            analysis_revision=analysis_revision,
            acknowledgment_revision=acknowledgment_revision,
            observed_action_version=observed_action_version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"replacement_result": replacement_result}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(ActionSkipRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/actions/{{action_id}}/skip/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("action_id", action_id)
            .add_error(401, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(409, ApiErrorDetail)
            .add_error(415, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicActionExecution,
            (
                None
                if response in (b"", "")
                else (
                    PublicActionExecution.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicActionExecution, response)
                )
            ),
        )


class RawActionsClient:
    """
    Raw-response client for ActionsClient.

    Each method delegates to the matching :class:`ActionsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: ActionsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def retrieve(
        self, action_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicActionExecution]:
        data = ActionsClient.retrieve(
            self._client, action_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def rerun_create(
        self, action_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicActionExecution]:
        data = ActionsClient.rerun_create(
            self._client, action_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def resume_create(
        self,
        action_id: str,
        *,
        suspension_paused_at: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicActionExecution]:
        data = ActionsClient.resume_create(
            self._client,
            action_id,
            suspension_paused_at=suspension_paused_at,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def skip_retrieve(
        self, action_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicActionSkipContext]:
        data = ActionsClient.skip_retrieve(
            self._client, action_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def skip_create(
        self,
        action_id: str,
        *,
        analysis_revision: int,
        acknowledgment_revision: int,
        observed_action_version: str,
        replacement_result: Union[dict, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicActionExecution]:
        data = ActionsClient.skip_create(
            self._client,
            action_id,
            analysis_revision=analysis_revision,
            acknowledgment_revision=acknowledgment_revision,
            observed_action_version=observed_action_version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"replacement_result": replacement_result}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncActionsClient(ActionsClient):
    """
    Async wrapper for ActionsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawActionsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawActionsClient(self)

    def retrieve(
        self, action_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[PublicActionExecution]:  # type: ignore[override]
        """
        Retrieve one redacted manual or completion-action execution.

        Minimum key scope is **Read**.

        Parameters
        ----------
        action_id : str
            UUID of a specific action execution. Obtain it from the action list for the run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicActionExecution

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.actions.retrieve(
                action_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().retrieve)(action_id, request_options=request_options)

    def rerun_create(
        self, action_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[PublicActionExecution]:  # type: ignore[override]
        """
        Deliberately replay one eligible action with no body or an empty object. Each accepted replay can repeat the external effect.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        action_id : str
            UUID of a specific action execution. Obtain it from the action list for the run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicActionExecution
            The newly created replay.

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.actions.rerun_create(
                action_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().rerun_create)(
            action_id, request_options=request_options
        )

    def resume_create(
        self,
        action_id: str,
        *,
        suspension_paused_at: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PublicActionExecution]:  # type: ignore[override]
        """
        After organization reinstatement, continue the original action using its saved request and schedule. Send its exact suspension pause timestamp. Repeating the same request returns the original execution. A separate credit hold continues to apply.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        action_id : str
            UUID of a specific action execution. Obtain it from the action list for the run.

        suspension_paused_at : str
            The exact pause timestamp returned by Get an action execution.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicActionExecution
            The existing execution after resume.

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.actions.resume_create(
                action_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                suspension_paused_at="2026-12-12T09:03:00.987654Z",
            )


        asyncio.run(main())
        """
        return to_async(super().resume_create)(
            action_id,
            suspension_paused_at=suspension_paused_at,
            request_options=request_options,
        )

    def skip_retrieve(
        self, action_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[PublicActionSkipContext]:  # type: ignore[override]
        """
        Describe frozen dependent paths without contacting any external provider.

        Minimum key scope is **Read**.

        Parameters
        ----------
        action_id : str
            UUID of a specific action execution. Obtain it from the action list for the run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicActionSkipContext

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.actions.skip_retrieve(
                action_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().skip_retrieve)(
            action_id, request_options=request_options
        )

    def skip_create(
        self,
        action_id: str,
        *,
        analysis_revision: int,
        acknowledgment_revision: int,
        observed_action_version: str,
        replacement_result: Union[dict, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PublicActionExecution]:  # type: ignore[override]
        """
        Skip and continue only the eligible original chain, never independent work.

        Minimum key scope is **Read/Run**.

        Parameters
        ----------
        action_id : str
            UUID of a specific action execution. Obtain it from the action list for the run.

        analysis_revision : int
            Revision of the visible analysis. Send the current revision with a correction to avoid overwriting later changes.

        acknowledgment_revision : int
            Revision of the run's review acknowledgment. Send the value from the current analysis to protect against stale edits and actions.

        observed_action_version : str
            Current action evidence token from the action detail. Send it to reject commands based on old evidence.

        replacement_result : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Result to record when the action is skipped or handled by the caller.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicActionExecution

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.actions.skip_create(
                action_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                analysis_revision=5,
                acknowledgment_revision=10,
                observed_action_version="observed_action_version",
            )


        asyncio.run(main())
        """
        return to_async(super().skip_create)(
            action_id,
            analysis_revision=analysis_revision,
            acknowledgment_revision=acknowledgment_revision,
            observed_action_version=observed_action_version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"replacement_result": replacement_result}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawActionsClient:
    """
    Async raw-response client for AsyncActionsClient.
    """

    def __init__(self, client: AsyncActionsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def retrieve(
        self, action_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicActionExecution]:
        data = await AsyncActionsClient.retrieve(
            self._client, action_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def rerun_create(
        self, action_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicActionExecution]:
        data = await AsyncActionsClient.rerun_create(
            self._client, action_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def resume_create(
        self,
        action_id: str,
        *,
        suspension_paused_at: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicActionExecution]:
        data = await AsyncActionsClient.resume_create(
            self._client,
            action_id,
            suspension_paused_at=suspension_paused_at,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def skip_retrieve(
        self, action_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PublicActionSkipContext]:
        data = await AsyncActionsClient.skip_retrieve(
            self._client, action_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def skip_create(
        self,
        action_id: str,
        *,
        analysis_revision: int,
        acknowledgment_revision: int,
        observed_action_version: str,
        replacement_result: Union[dict, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicActionExecution]:
        data = await AsyncActionsClient.skip_create(
            self._client,
            action_id,
            analysis_revision=analysis_revision,
            acknowledgment_revision=acknowledgment_revision,
            observed_action_version=observed_action_version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"replacement_result": replacement_result}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
