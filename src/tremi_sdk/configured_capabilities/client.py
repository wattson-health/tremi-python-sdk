from typing import Any, Optional, cast as _typing_cast, Dict, List, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.configured_capabilities_partial_update_bad_request_response import (
    ConfiguredCapabilitiesPartialUpdateBadRequestResponse_adapter,
)
from ..types.configured_capabilities_list_bad_request_response import (
    ConfiguredCapabilitiesListBadRequestResponse_adapter,
)
from ..types.configured_capabilities_deploy_create_bad_request_response import (
    ConfiguredCapabilitiesDeployCreateBadRequestResponse_adapter,
)
from ..types.configured_capabilities_create_bad_request_response import (
    ConfiguredCapabilitiesCreateBadRequestResponse_adapter,
)
from ..types import (
    ApiErrorDetail,
    ConfiguredCapabilitiesCreateBadRequestResponse,
    ConfiguredCapabilitiesDeployCreateBadRequestResponse,
    ConfiguredCapabilitiesListBadRequestResponse,
    ConfiguredCapabilitiesListRequestKind,
    ConfiguredCapabilitiesListRequestOrdering,
    ConfiguredCapabilitiesListRequestStatus,
    ConfiguredCapabilitiesPartialUpdateBadRequestResponse,
    PaginatedPublicConfiguredCapabilityList,
    PatchedPublicConfiguredCapability,
    PublicConfiguredCapability,
    PublicConfiguredCapabilityKindEnum,
    PublicConfiguredCapabilityStatusEnum,
    StrategyConfiguredCapabilityDeploymentError,
    StrategyConfiguredCapabilityDeployRequest,
)
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import TremiApiEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class ConfiguredCapabilitiesClient(BaseService):
    """
    Fern-style resource client for ConfiguredCapabilitiesClient.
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
        self._partial_update_config: SdkConfig = {}
        self._deploy_create_config: SdkConfig = {}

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

    def set_partial_update_config(self, config: SdkConfig):
        """
        Sets method-level configuration for partial_update.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._partial_update_config = config
        return self

    def set_deploy_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for deploy_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._deploy_create_config = config
        return self

    @property
    def with_raw_response(self) -> "RawConfiguredCapabilitiesClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawConfiguredCapabilitiesClient(self)

    @cast_models
    def list(
        self,
        *,
        app_key: Optional[str] = SENTINEL,
        component_key: Optional[str] = SENTINEL,
        connection: Optional[str] = SENTINEL,
        id: Optional[str] = SENTINEL,
        include_archived: Optional[bool] = SENTINEL,
        kind: Optional[List[ConfiguredCapabilitiesListRequestKind]] = SENTINEL,
        limit: Optional[int] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        ordering: Optional[List[ConfiguredCapabilitiesListRequestOrdering]] = SENTINEL,
        provider: Optional[str] = SENTINEL,
        search: Optional[str] = SENTINEL,
        status: Optional[List[ConfiguredCapabilitiesListRequestStatus]] = SENTINEL,
        strategy: Optional[str] = SENTINEL,
        strategy_run: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PaginatedPublicConfiguredCapabilityList:
        """
        List reusable capabilities or create an undeployed draft.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        app_key : typing.Optional[str]
            Filter component discovery to the app with this provider catalog key.

        component_key : typing.Optional[str]
            Filter configured capabilities by their originating provider component key.

        connection : typing.Optional[str]
            Stable UUID for this Strategy resource.

        id : typing.Optional[str]
            Filter results to the record with this UUID.

        include_archived : typing.Optional[bool]
            Set to true to include archived resources in the results.

        kind : typing.Optional[typing.Sequence[ConfiguredCapabilitiesListRequestKind]]
            Whether the configured component receives events or executes actions.

            * `event` - Event
            * `action` - Action

        limit : typing.Optional[int]
            Number of results to return per page.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        ordering : typing.Optional[typing.Sequence[ConfiguredCapabilitiesListRequestOrdering]]
            Ordering

            * `created_at` - Created at
            * `-created_at` - Created at (descending)
            * `updated_at` - Updated at
            * `-updated_at` - Updated at (descending)
            * `name` - Name
            * `-name` - Name (descending)
            * `kind` - Kind
            * `-kind` - Kind (descending)
            * `status` - Status
            * `-status` - Status (descending)

        provider : typing.Optional[str]
            Filter the list to the selected provider identifier.

        search : typing.Optional[str]
            Search text used to match the relevant automation, group, or app names.

        status : typing.Optional[typing.Sequence[ConfiguredCapabilitiesListRequestStatus]]
            Whether the capability is a draft, active, disabled, or archived.

            * `draft` - Draft
            * `active` - Active
            * `disabled` - Disabled
            * `archived` - Archived

        strategy : typing.Optional[str]
            Filter action executions by the owning automation UUID.

        strategy_run : typing.Optional[str]
            Filter action executions to one run UUID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedPublicConfiguredCapabilityList

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.configured_capabilities.list(
            app_key="app_key",
            component_key="component_key",
            connection="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            include_archived=False,
            kind=[
                "action"
            ],
            limit=2,
            offset=10,
            ordering=[
                "-created_at"
            ],
            provider="provider",
            search="search",
            status=[
                "active"
            ],
            strategy="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            strategy_run="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).is_optional().validate(app_key, "app_key")
        Validator(str).is_optional().validate(component_key, "component_key")
        Validator(str).is_optional().validate(connection, "connection")
        Validator(str).is_optional().validate(id, "id")
        Validator(bool).is_optional().validate(include_archived, "include_archived")
        Validator(
            ConfiguredCapabilitiesListRequestKind
        ).is_array().is_optional().validate(kind, "kind")
        Validator(int).is_optional().validate(limit, "limit")
        Validator(int).is_optional().validate(offset, "offset")
        Validator(
            ConfiguredCapabilitiesListRequestOrdering
        ).is_array().is_optional().validate(ordering, "ordering")
        Validator(str).is_optional().validate(provider, "provider")
        Validator(str).is_optional().validate(search, "search")
        Validator(
            ConfiguredCapabilitiesListRequestStatus
        ).is_array().is_optional().validate(status, "status")
        Validator(str).is_optional().validate(strategy, "strategy")
        Validator(str).is_optional().validate(strategy_run, "strategy_run")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/configured-capabilities/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_query("app_key", app_key)
            .add_query("component_key", component_key)
            .add_query("connection", connection)
            .add_query("id", id)
            .add_query("include_archived", include_archived)
            .add_query("kind", kind)
            .add_query("limit", limit)
            .add_query("offset", offset)
            .add_query("ordering", ordering, explode=False)
            .add_query("provider", provider)
            .add_query("search", search)
            .add_query("status", status)
            .add_query("strategy", strategy)
            .add_query("strategy_run", strategy_run)
            .add_error(401, ApiErrorDetail)
            .add_error(403, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, _response_status, content = self.send_request(serialized_request)
        return _typing_cast(
            PaginatedPublicConfiguredCapabilityList,
            (
                None
                if response in (b"", "")
                else (
                    PaginatedPublicConfiguredCapabilityList.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        PaginatedPublicConfiguredCapabilityList, response
                    )
                )
            ),
        )

    @cast_models
    def create(
        self,
        *,
        connection: str,
        name: str,
        kind: PublicConfiguredCapabilityKindEnum,
        status: PublicConfiguredCapabilityStatusEnum,
        app_key: str,
        app_name: str,
        component_key: str,
        component_name: str,
        component_version: str,
        id: Optional[str] = SENTINEL,
        provider: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        configured_properties: Optional[dict] = SENTINEL,
        configured_property_labels: Optional[Dict[str, str]] = SENTINEL,
        configuration_state_id: Optional[str] = SENTINEL,
        activation_error_code: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PublicConfiguredCapability:
        """
        List reusable capabilities or create an undeployed draft.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        connection : str
            Authorized provider account used by this capability.

        name : str
            Organization-visible name used in Strategy capability selectors.

        kind : PublicConfiguredCapabilityKindEnum
            * `event` - Event
            * `action` - Action

        status : PublicConfiguredCapabilityStatusEnum
            * `draft` - Draft
            * `active` - Active
            * `disabled` - Disabled
            * `archived` - Archived

        app_key : str
            Provider-stable application identifier.

        app_name : str
            Provider application display name captured during authoring.

        component_key : str
            Provider-stable event or action component identifier.

        component_name : str
            Provider component display name captured during authoring.

        component_version : str
            Exact provider component version configured for deployment.

        id : typing.Optional[str]
            Stable UUID for this Strategy resource.

        provider : typing.Optional[str]
            Integration that owns the selected app, account or component.

        description : typing.Optional[str]
            Optional explanation of the external event or action.

        version : typing.Optional[int]
            Monotonic provider-configuration version managed by the model manager.

        configured_properties : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Values supplied for the selected component's configurable properties.

        configured_property_labels : typing.Optional[typing.Dict[str, str]]
            Display labels saved for the selected option values.

        configuration_state_id : typing.Optional[str]
            Provider state token that links dependent option lookups to the configuration being edited.

        activation_error_code : typing.Optional[str]
            Stable non-secret code for the latest deployment failure.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicConfiguredCapability

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.configured_capabilities.create(
            connection="28223ad1-5890-4a0a-9ac4-1ba341b2406d",
            name="name",
            kind="event",
            status="draft",
            app_key="app_key",
            app_name="app_name",
            component_key="component_key",
            component_name="component_name",
            component_version="component_version",
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = PublicConfiguredCapability(
            connection=connection,
            name=name,
            kind=kind,
            status=status,
            app_key=app_key,
            app_name=app_name,
            component_key=component_key,
            component_name=component_name,
            component_version=component_version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "id": id,
                        "provider": provider,
                        "description": description,
                        "version": version,
                        "configured_properties": configured_properties,
                        "configured_property_labels": configured_property_labels,
                        "configuration_state_id": configuration_state_id,
                        "activation_error_code": activation_error_code,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(PublicConfiguredCapability).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/configured-capabilities/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_error(401, ApiErrorDetail)
            .add_error(403, ApiErrorDetail)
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
            PublicConfiguredCapability,
            (
                None
                if response in (b"", "")
                else (
                    PublicConfiguredCapability.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicConfiguredCapability, response)
                )
            ),
        )

    @cast_models
    def retrieve(
        self,
        configured_capability_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> PublicConfiguredCapability:
        """
        Retrieve or update one organization-owned configured capability.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        configured_capability_id : str
            UUID of the saved, configured action or trigger. Obtain it from the configured capabilities list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicConfiguredCapability

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.configured_capabilities.retrieve(
            configured_capability_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(configured_capability_id, "configured_capability_id")

        resolved_config = self._get_resolved_config(
            self._retrieve_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/configured-capabilities/{{configured_capability_id}}/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("configured_capability_id", configured_capability_id)
            .add_error(401, ApiErrorDetail)
            .add_error(403, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            PublicConfiguredCapability,
            (
                None
                if response in (b"", "")
                else (
                    PublicConfiguredCapability.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicConfiguredCapability, response)
                )
            ),
        )

    @cast_models
    def partial_update(
        self,
        configured_capability_id: str,
        *,
        id: Optional[str] = SENTINEL,
        connection: Optional[str] = SENTINEL,
        provider: Optional[str] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        kind: Optional[PublicConfiguredCapabilityKindEnum] = SENTINEL,
        status: Optional[PublicConfiguredCapabilityStatusEnum] = SENTINEL,
        version: Optional[int] = SENTINEL,
        app_key: Optional[str] = SENTINEL,
        app_name: Optional[str] = SENTINEL,
        component_key: Optional[str] = SENTINEL,
        component_name: Optional[str] = SENTINEL,
        component_version: Optional[str] = SENTINEL,
        configured_properties: Optional[dict] = SENTINEL,
        configured_property_labels: Optional[Dict[str, str]] = SENTINEL,
        configuration_state_id: Optional[str] = SENTINEL,
        activation_error_code: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PublicConfiguredCapability:
        """
        Retrieve or update one organization-owned configured capability.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        configured_capability_id : str
            UUID of the saved, configured action or trigger. Obtain it from the configured capabilities list.

        id : typing.Optional[str]
            Stable UUID for this Strategy resource.

        connection : typing.Optional[str]
            Authorized provider account used by this capability.

        provider : typing.Optional[str]
            Integration that owns the selected app, account or component.

        name : typing.Optional[str]
            Organization-visible name used in Strategy capability selectors.

        description : typing.Optional[str]
            Optional explanation of the external event or action.

        kind : typing.Optional[PublicConfiguredCapabilityKindEnum]
            * `event` - Event
            * `action` - Action

        status : typing.Optional[PublicConfiguredCapabilityStatusEnum]
            * `draft` - Draft
            * `active` - Active
            * `disabled` - Disabled
            * `archived` - Archived

        version : typing.Optional[int]
            Monotonic provider-configuration version managed by the model manager.

        app_key : typing.Optional[str]
            Provider-stable application identifier.

        app_name : typing.Optional[str]
            Provider application display name captured during authoring.

        component_key : typing.Optional[str]
            Provider-stable event or action component identifier.

        component_name : typing.Optional[str]
            Provider component display name captured during authoring.

        component_version : typing.Optional[str]
            Exact provider component version configured for deployment.

        configured_properties : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Values supplied for the selected component's configurable properties.

        configured_property_labels : typing.Optional[typing.Dict[str, str]]
            Display labels saved for the selected option values.

        configuration_state_id : typing.Optional[str]
            Provider state token that links dependent option lookups to the configuration being edited.

        activation_error_code : typing.Optional[str]
            Stable non-secret code for the latest deployment failure.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicConfiguredCapability

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.configured_capabilities.partial_update(
            configured_capability_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(configured_capability_id, "configured_capability_id")

        resolved_config = self._get_resolved_config(
            self._partial_update_config, request_options
        )

        request_body = PatchedPublicConfiguredCapability(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "id": id,
                        "connection": connection,
                        "provider": provider,
                        "name": name,
                        "description": description,
                        "kind": kind,
                        "status": status,
                        "version": version,
                        "app_key": app_key,
                        "app_name": app_name,
                        "component_key": component_key,
                        "component_name": component_name,
                        "component_version": component_version,
                        "configured_properties": configured_properties,
                        "configured_property_labels": configured_property_labels,
                        "configuration_state_id": configuration_state_id,
                        "activation_error_code": activation_error_code,
                    }.items()
                    if v is not SENTINEL
                }
            )
        )
        Validator(PatchedPublicConfiguredCapability).is_optional().validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/configured-capabilities/{{configured_capability_id}}/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("configured_capability_id", configured_capability_id)
            .add_error(401, ApiErrorDetail)
            .add_error(403, ApiErrorDetail)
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
            PublicConfiguredCapability,
            (
                None
                if response in (b"", "")
                else (
                    PublicConfiguredCapability.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicConfiguredCapability, response)
                )
            ),
        )

    @cast_models
    def deploy_create(
        self,
        configured_capability_id: str,
        *,
        expected_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PublicConfiguredCapability:
        """
        Activate only the dependency version the user confirmed.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        configured_capability_id : str
            UUID of the saved, configured action or trigger. Obtain it from the configured capabilities list.

        expected_version : typing.Optional[int]
            Version of the configured capability you reviewed. Supply it to stop deployment if another edit has changed the settings.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicConfiguredCapability

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.configured_capabilities.deploy_create(
            configured_capability_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(configured_capability_id, "configured_capability_id")

        resolved_config = self._get_resolved_config(
            self._deploy_create_config, request_options
        )

        request_body = StrategyConfiguredCapabilityDeployRequest(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"expected_version": expected_version}.items()
                    if v is not SENTINEL
                }
            )
        )
        Validator(StrategyConfiguredCapabilityDeployRequest).is_optional().validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/configured-capabilities/{{configured_capability_id}}/deploy/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("configured_capability_id", configured_capability_id)
            .add_error(401, ApiErrorDetail)
            .add_error(403, ApiErrorDetail)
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
            PublicConfiguredCapability,
            (
                None
                if response in (b"", "")
                else (
                    PublicConfiguredCapability.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicConfiguredCapability, response)
                )
            ),
        )


class RawConfiguredCapabilitiesClient:
    """
    Raw-response client for ConfiguredCapabilitiesClient.

    Each method delegates to the matching :class:`ConfiguredCapabilitiesClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: ConfiguredCapabilitiesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        app_key: Optional[str] = SENTINEL,
        component_key: Optional[str] = SENTINEL,
        connection: Optional[str] = SENTINEL,
        id: Optional[str] = SENTINEL,
        include_archived: Optional[bool] = SENTINEL,
        kind: Optional[List[ConfiguredCapabilitiesListRequestKind]] = SENTINEL,
        limit: Optional[int] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        ordering: Optional[List[ConfiguredCapabilitiesListRequestOrdering]] = SENTINEL,
        provider: Optional[str] = SENTINEL,
        search: Optional[str] = SENTINEL,
        status: Optional[List[ConfiguredCapabilitiesListRequestStatus]] = SENTINEL,
        strategy: Optional[str] = SENTINEL,
        strategy_run: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedPublicConfiguredCapabilityList]:
        data = ConfiguredCapabilitiesClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "app_key": app_key,
                        "component_key": component_key,
                        "connection": connection,
                        "id": id,
                        "include_archived": include_archived,
                        "kind": kind,
                        "limit": limit,
                        "offset": offset,
                        "ordering": ordering,
                        "provider": provider,
                        "search": search,
                        "status": status,
                        "strategy": strategy,
                        "strategy_run": strategy_run,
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
        connection: str,
        name: str,
        kind: PublicConfiguredCapabilityKindEnum,
        status: PublicConfiguredCapabilityStatusEnum,
        app_key: str,
        app_name: str,
        component_key: str,
        component_name: str,
        component_version: str,
        id: Optional[str] = SENTINEL,
        provider: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        configured_properties: Optional[dict] = SENTINEL,
        configured_property_labels: Optional[Dict[str, str]] = SENTINEL,
        configuration_state_id: Optional[str] = SENTINEL,
        activation_error_code: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicConfiguredCapability]:
        data = ConfiguredCapabilitiesClient.create(
            self._client,
            connection=connection,
            name=name,
            kind=kind,
            status=status,
            app_key=app_key,
            app_name=app_name,
            component_key=component_key,
            component_name=component_name,
            component_version=component_version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "id": id,
                        "provider": provider,
                        "description": description,
                        "version": version,
                        "configured_properties": configured_properties,
                        "configured_property_labels": configured_property_labels,
                        "configuration_state_id": configuration_state_id,
                        "activation_error_code": activation_error_code,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def retrieve(
        self,
        configured_capability_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicConfiguredCapability]:
        data = ConfiguredCapabilitiesClient.retrieve(
            self._client, configured_capability_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def partial_update(
        self,
        configured_capability_id: str,
        *,
        id: Optional[str] = SENTINEL,
        connection: Optional[str] = SENTINEL,
        provider: Optional[str] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        kind: Optional[PublicConfiguredCapabilityKindEnum] = SENTINEL,
        status: Optional[PublicConfiguredCapabilityStatusEnum] = SENTINEL,
        version: Optional[int] = SENTINEL,
        app_key: Optional[str] = SENTINEL,
        app_name: Optional[str] = SENTINEL,
        component_key: Optional[str] = SENTINEL,
        component_name: Optional[str] = SENTINEL,
        component_version: Optional[str] = SENTINEL,
        configured_properties: Optional[dict] = SENTINEL,
        configured_property_labels: Optional[Dict[str, str]] = SENTINEL,
        configuration_state_id: Optional[str] = SENTINEL,
        activation_error_code: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicConfiguredCapability]:
        data = ConfiguredCapabilitiesClient.partial_update(
            self._client,
            configured_capability_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "id": id,
                        "connection": connection,
                        "provider": provider,
                        "name": name,
                        "description": description,
                        "kind": kind,
                        "status": status,
                        "version": version,
                        "app_key": app_key,
                        "app_name": app_name,
                        "component_key": component_key,
                        "component_name": component_name,
                        "component_version": component_version,
                        "configured_properties": configured_properties,
                        "configured_property_labels": configured_property_labels,
                        "configuration_state_id": configuration_state_id,
                        "activation_error_code": activation_error_code,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def deploy_create(
        self,
        configured_capability_id: str,
        *,
        expected_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicConfiguredCapability]:
        data = ConfiguredCapabilitiesClient.deploy_create(
            self._client,
            configured_capability_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"expected_version": expected_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncConfiguredCapabilitiesClient(ConfiguredCapabilitiesClient):
    """
    Async wrapper for ConfiguredCapabilitiesClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawConfiguredCapabilitiesClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawConfiguredCapabilitiesClient(self)

    def list(
        self,
        *,
        app_key: Optional[str] = SENTINEL,
        component_key: Optional[str] = SENTINEL,
        connection: Optional[str] = SENTINEL,
        id: Optional[str] = SENTINEL,
        include_archived: Optional[bool] = SENTINEL,
        kind: Optional[List[ConfiguredCapabilitiesListRequestKind]] = SENTINEL,
        limit: Optional[int] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        ordering: Optional[List[ConfiguredCapabilitiesListRequestOrdering]] = SENTINEL,
        provider: Optional[str] = SENTINEL,
        search: Optional[str] = SENTINEL,
        status: Optional[List[ConfiguredCapabilitiesListRequestStatus]] = SENTINEL,
        strategy: Optional[str] = SENTINEL,
        strategy_run: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PaginatedPublicConfiguredCapabilityList]:  # type: ignore[override]
        """
        List reusable capabilities or create an undeployed draft.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        app_key : typing.Optional[str]
            Filter component discovery to the app with this provider catalog key.

        component_key : typing.Optional[str]
            Filter configured capabilities by their originating provider component key.

        connection : typing.Optional[str]
            Stable UUID for this Strategy resource.

        id : typing.Optional[str]
            Filter results to the record with this UUID.

        include_archived : typing.Optional[bool]
            Set to true to include archived resources in the results.

        kind : typing.Optional[typing.Sequence[ConfiguredCapabilitiesListRequestKind]]
            Whether the configured component receives events or executes actions.

            * `event` - Event
            * `action` - Action

        limit : typing.Optional[int]
            Number of results to return per page.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        ordering : typing.Optional[typing.Sequence[ConfiguredCapabilitiesListRequestOrdering]]
            Ordering

            * `created_at` - Created at
            * `-created_at` - Created at (descending)
            * `updated_at` - Updated at
            * `-updated_at` - Updated at (descending)
            * `name` - Name
            * `-name` - Name (descending)
            * `kind` - Kind
            * `-kind` - Kind (descending)
            * `status` - Status
            * `-status` - Status (descending)

        provider : typing.Optional[str]
            Filter the list to the selected provider identifier.

        search : typing.Optional[str]
            Search text used to match the relevant automation, group, or app names.

        status : typing.Optional[typing.Sequence[ConfiguredCapabilitiesListRequestStatus]]
            Whether the capability is a draft, active, disabled, or archived.

            * `draft` - Draft
            * `active` - Active
            * `disabled` - Disabled
            * `archived` - Archived

        strategy : typing.Optional[str]
            Filter action executions by the owning automation UUID.

        strategy_run : typing.Optional[str]
            Filter action executions to one run UUID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedPublicConfiguredCapabilityList

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.configured_capabilities.list(
                app_key="app_key",
                component_key="component_key",
                connection="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                include_archived=False,
                kind=[
                    "action"
                ],
                limit=2,
                offset=10,
                ordering=[
                    "-created_at"
                ],
                provider="provider",
                search="search",
                status=[
                    "active"
                ],
                strategy="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                strategy_run="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "app_key": app_key,
                        "component_key": component_key,
                        "connection": connection,
                        "id": id,
                        "include_archived": include_archived,
                        "kind": kind,
                        "limit": limit,
                        "offset": offset,
                        "ordering": ordering,
                        "provider": provider,
                        "search": search,
                        "status": status,
                        "strategy": strategy,
                        "strategy_run": strategy_run,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def create(
        self,
        *,
        connection: str,
        name: str,
        kind: PublicConfiguredCapabilityKindEnum,
        status: PublicConfiguredCapabilityStatusEnum,
        app_key: str,
        app_name: str,
        component_key: str,
        component_name: str,
        component_version: str,
        id: Optional[str] = SENTINEL,
        provider: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        configured_properties: Optional[dict] = SENTINEL,
        configured_property_labels: Optional[Dict[str, str]] = SENTINEL,
        configuration_state_id: Optional[str] = SENTINEL,
        activation_error_code: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PublicConfiguredCapability]:  # type: ignore[override]
        """
        List reusable capabilities or create an undeployed draft.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        connection : str
            Authorized provider account used by this capability.

        name : str
            Organization-visible name used in Strategy capability selectors.

        kind : PublicConfiguredCapabilityKindEnum
            * `event` - Event
            * `action` - Action

        status : PublicConfiguredCapabilityStatusEnum
            * `draft` - Draft
            * `active` - Active
            * `disabled` - Disabled
            * `archived` - Archived

        app_key : str
            Provider-stable application identifier.

        app_name : str
            Provider application display name captured during authoring.

        component_key : str
            Provider-stable event or action component identifier.

        component_name : str
            Provider component display name captured during authoring.

        component_version : str
            Exact provider component version configured for deployment.

        id : typing.Optional[str]
            Stable UUID for this Strategy resource.

        provider : typing.Optional[str]
            Integration that owns the selected app, account or component.

        description : typing.Optional[str]
            Optional explanation of the external event or action.

        version : typing.Optional[int]
            Monotonic provider-configuration version managed by the model manager.

        configured_properties : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Values supplied for the selected component's configurable properties.

        configured_property_labels : typing.Optional[typing.Dict[str, str]]
            Display labels saved for the selected option values.

        configuration_state_id : typing.Optional[str]
            Provider state token that links dependent option lookups to the configuration being edited.

        activation_error_code : typing.Optional[str]
            Stable non-secret code for the latest deployment failure.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicConfiguredCapability

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.configured_capabilities.create(
                connection="28223ad1-5890-4a0a-9ac4-1ba341b2406d",
                name="name",
                kind="event",
                status="draft",
                app_key="app_key",
                app_name="app_name",
                component_key="component_key",
                component_name="component_name",
                component_version="component_version",
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            connection=connection,
            name=name,
            kind=kind,
            status=status,
            app_key=app_key,
            app_name=app_name,
            component_key=component_key,
            component_name=component_name,
            component_version=component_version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "id": id,
                        "provider": provider,
                        "description": description,
                        "version": version,
                        "configured_properties": configured_properties,
                        "configured_property_labels": configured_property_labels,
                        "configuration_state_id": configuration_state_id,
                        "activation_error_code": activation_error_code,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def retrieve(
        self,
        configured_capability_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PublicConfiguredCapability]:  # type: ignore[override]
        """
        Retrieve or update one organization-owned configured capability.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        configured_capability_id : str
            UUID of the saved, configured action or trigger. Obtain it from the configured capabilities list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicConfiguredCapability

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.configured_capabilities.retrieve(
                configured_capability_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().retrieve)(
            configured_capability_id, request_options=request_options
        )

    def partial_update(
        self,
        configured_capability_id: str,
        *,
        id: Optional[str] = SENTINEL,
        connection: Optional[str] = SENTINEL,
        provider: Optional[str] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        kind: Optional[PublicConfiguredCapabilityKindEnum] = SENTINEL,
        status: Optional[PublicConfiguredCapabilityStatusEnum] = SENTINEL,
        version: Optional[int] = SENTINEL,
        app_key: Optional[str] = SENTINEL,
        app_name: Optional[str] = SENTINEL,
        component_key: Optional[str] = SENTINEL,
        component_name: Optional[str] = SENTINEL,
        component_version: Optional[str] = SENTINEL,
        configured_properties: Optional[dict] = SENTINEL,
        configured_property_labels: Optional[Dict[str, str]] = SENTINEL,
        configuration_state_id: Optional[str] = SENTINEL,
        activation_error_code: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PublicConfiguredCapability]:  # type: ignore[override]
        """
        Retrieve or update one organization-owned configured capability.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        configured_capability_id : str
            UUID of the saved, configured action or trigger. Obtain it from the configured capabilities list.

        id : typing.Optional[str]
            Stable UUID for this Strategy resource.

        connection : typing.Optional[str]
            Authorized provider account used by this capability.

        provider : typing.Optional[str]
            Integration that owns the selected app, account or component.

        name : typing.Optional[str]
            Organization-visible name used in Strategy capability selectors.

        description : typing.Optional[str]
            Optional explanation of the external event or action.

        kind : typing.Optional[PublicConfiguredCapabilityKindEnum]
            * `event` - Event
            * `action` - Action

        status : typing.Optional[PublicConfiguredCapabilityStatusEnum]
            * `draft` - Draft
            * `active` - Active
            * `disabled` - Disabled
            * `archived` - Archived

        version : typing.Optional[int]
            Monotonic provider-configuration version managed by the model manager.

        app_key : typing.Optional[str]
            Provider-stable application identifier.

        app_name : typing.Optional[str]
            Provider application display name captured during authoring.

        component_key : typing.Optional[str]
            Provider-stable event or action component identifier.

        component_name : typing.Optional[str]
            Provider component display name captured during authoring.

        component_version : typing.Optional[str]
            Exact provider component version configured for deployment.

        configured_properties : typing.Optional[typing.Dict[str, typing.Optional[typing.Any]]]
            Values supplied for the selected component's configurable properties.

        configured_property_labels : typing.Optional[typing.Dict[str, str]]
            Display labels saved for the selected option values.

        configuration_state_id : typing.Optional[str]
            Provider state token that links dependent option lookups to the configuration being edited.

        activation_error_code : typing.Optional[str]
            Stable non-secret code for the latest deployment failure.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicConfiguredCapability

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.configured_capabilities.partial_update(
                configured_capability_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().partial_update)(
            configured_capability_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "id": id,
                        "connection": connection,
                        "provider": provider,
                        "name": name,
                        "description": description,
                        "kind": kind,
                        "status": status,
                        "version": version,
                        "app_key": app_key,
                        "app_name": app_name,
                        "component_key": component_key,
                        "component_name": component_name,
                        "component_version": component_version,
                        "configured_properties": configured_properties,
                        "configured_property_labels": configured_property_labels,
                        "configuration_state_id": configuration_state_id,
                        "activation_error_code": activation_error_code,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def deploy_create(
        self,
        configured_capability_id: str,
        *,
        expected_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PublicConfiguredCapability]:  # type: ignore[override]
        """
        Activate only the dependency version the user confirmed.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        configured_capability_id : str
            UUID of the saved, configured action or trigger. Obtain it from the configured capabilities list.

        expected_version : typing.Optional[int]
            Version of the configured capability you reviewed. Supply it to stop deployment if another edit has changed the settings.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicConfiguredCapability

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.configured_capabilities.deploy_create(
                configured_capability_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().deploy_create)(
            configured_capability_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"expected_version": expected_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawConfiguredCapabilitiesClient:
    """
    Async raw-response client for AsyncConfiguredCapabilitiesClient.
    """

    def __init__(self, client: AsyncConfiguredCapabilitiesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        app_key: Optional[str] = SENTINEL,
        component_key: Optional[str] = SENTINEL,
        connection: Optional[str] = SENTINEL,
        id: Optional[str] = SENTINEL,
        include_archived: Optional[bool] = SENTINEL,
        kind: Optional[List[ConfiguredCapabilitiesListRequestKind]] = SENTINEL,
        limit: Optional[int] = SENTINEL,
        offset: Optional[int] = SENTINEL,
        ordering: Optional[List[ConfiguredCapabilitiesListRequestOrdering]] = SENTINEL,
        provider: Optional[str] = SENTINEL,
        search: Optional[str] = SENTINEL,
        status: Optional[List[ConfiguredCapabilitiesListRequestStatus]] = SENTINEL,
        strategy: Optional[str] = SENTINEL,
        strategy_run: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedPublicConfiguredCapabilityList]:
        data = await AsyncConfiguredCapabilitiesClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "app_key": app_key,
                        "component_key": component_key,
                        "connection": connection,
                        "id": id,
                        "include_archived": include_archived,
                        "kind": kind,
                        "limit": limit,
                        "offset": offset,
                        "ordering": ordering,
                        "provider": provider,
                        "search": search,
                        "status": status,
                        "strategy": strategy,
                        "strategy_run": strategy_run,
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
        connection: str,
        name: str,
        kind: PublicConfiguredCapabilityKindEnum,
        status: PublicConfiguredCapabilityStatusEnum,
        app_key: str,
        app_name: str,
        component_key: str,
        component_name: str,
        component_version: str,
        id: Optional[str] = SENTINEL,
        provider: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        configured_properties: Optional[dict] = SENTINEL,
        configured_property_labels: Optional[Dict[str, str]] = SENTINEL,
        configuration_state_id: Optional[str] = SENTINEL,
        activation_error_code: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicConfiguredCapability]:
        data = await AsyncConfiguredCapabilitiesClient.create(
            self._client,
            connection=connection,
            name=name,
            kind=kind,
            status=status,
            app_key=app_key,
            app_name=app_name,
            component_key=component_key,
            component_name=component_name,
            component_version=component_version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "id": id,
                        "provider": provider,
                        "description": description,
                        "version": version,
                        "configured_properties": configured_properties,
                        "configured_property_labels": configured_property_labels,
                        "configuration_state_id": configuration_state_id,
                        "activation_error_code": activation_error_code,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def retrieve(
        self,
        configured_capability_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicConfiguredCapability]:
        data = await AsyncConfiguredCapabilitiesClient.retrieve(
            self._client, configured_capability_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def partial_update(
        self,
        configured_capability_id: str,
        *,
        id: Optional[str] = SENTINEL,
        connection: Optional[str] = SENTINEL,
        provider: Optional[str] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        kind: Optional[PublicConfiguredCapabilityKindEnum] = SENTINEL,
        status: Optional[PublicConfiguredCapabilityStatusEnum] = SENTINEL,
        version: Optional[int] = SENTINEL,
        app_key: Optional[str] = SENTINEL,
        app_name: Optional[str] = SENTINEL,
        component_key: Optional[str] = SENTINEL,
        component_name: Optional[str] = SENTINEL,
        component_version: Optional[str] = SENTINEL,
        configured_properties: Optional[dict] = SENTINEL,
        configured_property_labels: Optional[Dict[str, str]] = SENTINEL,
        configuration_state_id: Optional[str] = SENTINEL,
        activation_error_code: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicConfiguredCapability]:
        data = await AsyncConfiguredCapabilitiesClient.partial_update(
            self._client,
            configured_capability_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "id": id,
                        "connection": connection,
                        "provider": provider,
                        "name": name,
                        "description": description,
                        "kind": kind,
                        "status": status,
                        "version": version,
                        "app_key": app_key,
                        "app_name": app_name,
                        "component_key": component_key,
                        "component_name": component_name,
                        "component_version": component_version,
                        "configured_properties": configured_properties,
                        "configured_property_labels": configured_property_labels,
                        "configuration_state_id": configuration_state_id,
                        "activation_error_code": activation_error_code,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def deploy_create(
        self,
        configured_capability_id: str,
        *,
        expected_version: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicConfiguredCapability]:
        data = await AsyncConfiguredCapabilitiesClient.deploy_create(
            self._client,
            configured_capability_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"expected_version": expected_version}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
