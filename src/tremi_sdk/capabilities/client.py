from typing import Any, Optional, cast as _typing_cast, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.capabilities_providers_retrieve_forbidden_response import (
    CapabilitiesProvidersRetrieveForbiddenResponse_adapter,
)
from ..types.capabilities_components_retrieve_forbidden_response import (
    CapabilitiesComponentsRetrieveForbiddenResponse_adapter,
)
from ..types.capabilities_components_retrieve_bad_request_response import (
    CapabilitiesComponentsRetrieveBadRequestResponse_adapter,
)
from ..types.capabilities_components_properties_options_retrieve_forbidden_response import (
    CapabilitiesComponentsPropertiesOptionsRetrieveForbiddenResponse_adapter,
)
from ..types.capabilities_components_properties_options_retrieve_bad_request_response import (
    CapabilitiesComponentsPropertiesOptionsRetrieveBadRequestResponse_adapter,
)
from ..types.capabilities_components_configuration_retrieve_forbidden_response import (
    CapabilitiesComponentsConfigurationRetrieveForbiddenResponse_adapter,
)
from ..types.capabilities_components_configuration_retrieve_bad_request_response import (
    CapabilitiesComponentsConfigurationRetrieveBadRequestResponse_adapter,
)
from ..types.capabilities_components_configuration_bundle_retrieve_forbidden_response import (
    CapabilitiesComponentsConfigurationBundleRetrieveForbiddenResponse_adapter,
)
from ..types.capabilities_components_configuration_bundle_retrieve_bad_request_response import (
    CapabilitiesComponentsConfigurationBundleRetrieveBadRequestResponse_adapter,
)
from ..types.capabilities_apps_retrieve_forbidden_response import (
    CapabilitiesAppsRetrieveForbiddenResponse_adapter,
)
from ..types.capabilities_apps_retrieve_bad_request_response import (
    CapabilitiesAppsRetrieveBadRequestResponse_adapter,
)
from ..types import (
    ApiErrorDetail,
    CapabilitiesAppsRetrieveBadRequestResponse,
    CapabilitiesAppsRetrieveForbiddenResponse,
    CapabilitiesComponentsConfigurationBundleRetrieveBadRequestResponse,
    CapabilitiesComponentsConfigurationBundleRetrieveForbiddenResponse,
    CapabilitiesComponentsConfigurationRetrieveBadRequestResponse,
    CapabilitiesComponentsConfigurationRetrieveForbiddenResponse,
    CapabilitiesComponentsPropertiesOptionsRetrieveBadRequestResponse,
    CapabilitiesComponentsPropertiesOptionsRetrieveForbiddenResponse,
    CapabilitiesComponentsRetrieveBadRequestResponse,
    CapabilitiesComponentsRetrieveForbiddenResponse,
    CapabilitiesComponentsRetrieveRequestKind,
    CapabilitiesProvidersRetrieveForbiddenResponse,
    StrategyCapabilityAppListProjection,
    StrategyCapabilityConfigurationBundleProjection,
    StrategyCapabilityListProjection,
    StrategyCapabilityOptionListProjection,
    StrategyCapabilityPropertyListProjection,
    StrategyCapabilityProviderListProjection,
)
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import TremiApiEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class CapabilitiesClient(BaseService):
    """
    Fern-style resource client for CapabilitiesClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._apps_retrieve_config: SdkConfig = {}
        self._components_retrieve_config: SdkConfig = {}
        self._components_configuration_retrieve_config: SdkConfig = {}
        self._components_configuration_bundle_retrieve_config: SdkConfig = {}
        self._components_properties_options_retrieve_config: SdkConfig = {}
        self._providers_retrieve_config: SdkConfig = {}

    def set_apps_retrieve_config(self, config: SdkConfig):
        """
        Sets method-level configuration for apps_retrieve.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._apps_retrieve_config = config
        return self

    def set_components_retrieve_config(self, config: SdkConfig):
        """
        Sets method-level configuration for components_retrieve.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._components_retrieve_config = config
        return self

    def set_components_configuration_retrieve_config(self, config: SdkConfig):
        """
        Sets method-level configuration for components_configuration_retrieve.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._components_configuration_retrieve_config = config
        return self

    def set_components_configuration_bundle_retrieve_config(self, config: SdkConfig):
        """
        Sets method-level configuration for components_configuration_bundle_retrieve.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._components_configuration_bundle_retrieve_config = config
        return self

    def set_components_properties_options_retrieve_config(self, config: SdkConfig):
        """
        Sets method-level configuration for components_properties_options_retrieve.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._components_properties_options_retrieve_config = config
        return self

    def set_providers_retrieve_config(self, config: SdkConfig):
        """
        Sets method-level configuration for providers_retrieve.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._providers_retrieve_config = config
        return self

    @property
    def with_raw_response(self) -> "RawCapabilitiesClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawCapabilitiesClient(self)

    @cast_models
    def apps_retrieve(
        self,
        *,
        provider: str,
        connection: Optional[str] = SENTINEL,
        cursor: Optional[str] = SENTINEL,
        limit: Optional[int] = SENTINEL,
        search: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> StrategyCapabilityAppListProjection:
        """
        Return one bounded provider application page.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        provider : str
            Registered Strategy capability adapter key.

        connection : typing.Optional[str]
            Filter or resolve provider options using this organization-owned connection UUID.

        cursor : typing.Optional[str]
            Opaque token for the next page of provider results. Copy the cursor returned for the preceding page.

        limit : typing.Optional[int]
            Maximum number of entries to return on this page, subject to the endpoint's limit.

        search : typing.Optional[str]
            Search text used to match the relevant automation, group, or app names.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyCapabilityAppListProjection

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.capabilities.apps_retrieve(
            provider="provider",
            connection="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            cursor="cursor",
            limit=5,
            search="search",
        )
        """

        Validator(str).validate(provider, "provider")
        Validator(str).is_optional().validate(connection, "connection")
        Validator(str).is_optional().validate(cursor, "cursor")
        Validator(int).is_optional().validate(limit, "limit")
        Validator(str).is_optional().validate(search, "search")

        resolved_config = self._get_resolved_config(
            self._apps_retrieve_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/capabilities/apps/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_query("connection", connection)
            .add_query("cursor", cursor)
            .add_query("limit", limit)
            .add_query("provider", provider)
            .add_query("search", search)
            .add_error(401, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            StrategyCapabilityAppListProjection,
            (
                None
                if response in (b"", "")
                else (
                    StrategyCapabilityAppListProjection.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        StrategyCapabilityAppListProjection, response
                    )
                )
            ),
        )

    @cast_models
    def components_retrieve(
        self,
        *,
        kind: CapabilitiesComponentsRetrieveRequestKind,
        provider: str,
        app_key: Optional[str] = SENTINEL,
        connection: Optional[str] = SENTINEL,
        search: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> StrategyCapabilityListProjection:
        """
        Return component choices filtered by direction and application.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        kind : CapabilitiesComponentsRetrieveRequestKind
            * `event` - event
            * `action` - action

        provider : str
            Registered Strategy capability adapter key.

        app_key : typing.Optional[str]
            Filter component discovery to the app with this provider catalog key.

        connection : typing.Optional[str]
            Filter or resolve provider options using this organization-owned connection UUID.

        search : typing.Optional[str]
            Search text used to match the relevant automation, group, or app names.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyCapabilityListProjection

        Examples
        --------
        from tremi_sdk import TremiApi
        from tremi_sdk.types import CapabilitiesComponentsRetrieveRequestKind

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.capabilities.components_retrieve(
            kind="event",
            provider="provider",
            app_key="app_key",
            connection="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            search="search",
        )
        """

        Validator(CapabilitiesComponentsRetrieveRequestKind).validate(kind, "kind")
        Validator(str).validate(provider, "provider")
        Validator(str).is_optional().validate(app_key, "app_key")
        Validator(str).is_optional().validate(connection, "connection")
        Validator(str).is_optional().validate(search, "search")

        resolved_config = self._get_resolved_config(
            self._components_retrieve_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/capabilities/components/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_query("app_key", app_key)
            .add_query("connection", connection)
            .add_query("kind", kind)
            .add_query("provider", provider)
            .add_query("search", search)
            .add_error(401, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            StrategyCapabilityListProjection,
            (
                None
                if response in (b"", "")
                else (
                    StrategyCapabilityListProjection.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(StrategyCapabilityListProjection, response)
                )
            ),
        )

    @cast_models
    def components_configuration_retrieve(
        self,
        component_key: str,
        *,
        provider: str,
        version: str,
        connection: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> StrategyCapabilityPropertyListProjection:
        """
        Return property metadata used to build the component form.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        component_key : str
            Provider's component key for this action or trigger. Use the key returned by component discovery.

        provider : str
            Registered Strategy capability adapter key.

        version : str
            Exact provider component version to inspect. Omit it to use the default version offered by the catalog.

        connection : typing.Optional[str]
            Filter or resolve provider options using this organization-owned connection UUID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyCapabilityPropertyListProjection

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.capabilities.components_configuration_retrieve(
            component_key="component_key",
            provider="provider",
            version="version",
            connection="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(component_key, "component_key")
        Validator(str).validate(provider, "provider")
        Validator(str).validate(version, "version")
        Validator(str).is_optional().validate(connection, "connection")

        resolved_config = self._get_resolved_config(
            self._components_configuration_retrieve_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/capabilities/components/{{component_key}}/configuration/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("component_key", component_key)
            .add_query("connection", connection)
            .add_query("provider", provider)
            .add_query("version", version)
            .add_error(401, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            StrategyCapabilityPropertyListProjection,
            (
                None
                if response in (b"", "")
                else (
                    StrategyCapabilityPropertyListProjection.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        StrategyCapabilityPropertyListProjection, response
                    )
                )
            ),
        )

    @cast_models
    def components_configuration_bundle_retrieve(
        self,
        component_key: str,
        *,
        connection: str,
        provider: str,
        version: str,
        configuration_state_id: Optional[str] = SENTINEL,
        configured_properties: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> StrategyCapabilityConfigurationBundleProjection:
        """
        Build one read-only component configuration response.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        component_key : str
            Provider's component key for this action or trigger. Use the key returned by component discovery.

        connection : str
            Filter or resolve provider options using this organization-owned connection UUID.

        provider : str
            Registered Strategy capability adapter key.

        version : str
            Exact provider component version to inspect. Omit it to use the default version offered by the catalog.

        configuration_state_id : typing.Optional[str]
            Provider-issued identifier for the configuration being edited. Forward the state returned by the previous configuration step when requesting dependent properties or options.

        configured_properties : typing.Optional[str]
            JSON-encoded object of already configured capability properties.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyCapabilityConfigurationBundleProjection

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.capabilities.components_configuration_bundle_retrieve(
            component_key="component_key",
            connection="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            provider="provider",
            version="version",
            configuration_state_id="configuration_state_id",
            configured_properties="configured_properties",
        )
        """

        Validator(str).validate(component_key, "component_key")
        Validator(str).validate(connection, "connection")
        Validator(str).validate(provider, "provider")
        Validator(str).validate(version, "version")
        Validator(str).is_optional().validate(
            configuration_state_id, "configuration_state_id"
        )
        Validator(str).is_optional().validate(
            configured_properties, "configured_properties"
        )

        resolved_config = self._get_resolved_config(
            self._components_configuration_bundle_retrieve_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/capabilities/components/{{component_key}}/configuration-bundle/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("component_key", component_key)
            .add_query("configuration_state_id", configuration_state_id)
            .add_query("configured_properties", configured_properties)
            .add_query("connection", connection)
            .add_query("provider", provider)
            .add_query("version", version)
            .add_error(401, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            StrategyCapabilityConfigurationBundleProjection,
            (
                None
                if response in (b"", "")
                else (
                    StrategyCapabilityConfigurationBundleProjection.model_validate(
                        response
                    )
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        StrategyCapabilityConfigurationBundleProjection, response
                    )
                )
            ),
        )

    @cast_models
    def components_properties_options_retrieve(
        self,
        component_key: str,
        property_key: str,
        *,
        provider: str,
        version: str,
        configuration_state_id: Optional[str] = SENTINEL,
        configured_properties: Optional[str] = SENTINEL,
        connection: Optional[str] = SENTINEL,
        search: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> StrategyCapabilityOptionListProjection:
        """
        Return property choices using current upstream property selections.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        component_key : str
            Provider's component key for this action or trigger. Use the key returned by component discovery.

        property_key : str
            Name of the configurable property whose available choices you want to look up. Obtain it from component configuration.

        provider : str
            Registered Strategy capability adapter key.

        version : str
            Exact provider component version to inspect. Omit it to use the default version offered by the catalog.

        configuration_state_id : typing.Optional[str]
            Provider-issued identifier for the configuration being edited. Forward the state returned by the previous configuration step when requesting dependent properties or options.

        configured_properties : typing.Optional[str]
            JSON-encoded object of already configured capability properties.

        connection : typing.Optional[str]
            Filter or resolve provider options using this organization-owned connection UUID.

        search : typing.Optional[str]
            Search text used to match the relevant automation, group, or app names.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyCapabilityOptionListProjection

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.capabilities.components_properties_options_retrieve(
            component_key="component_key",
            property_key="property_key",
            provider="provider",
            version="version",
            configuration_state_id="configuration_state_id",
            configured_properties="configured_properties",
            connection="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            search="search",
        )
        """

        Validator(str).validate(component_key, "component_key")
        Validator(str).validate(property_key, "property_key")
        Validator(str).validate(provider, "provider")
        Validator(str).validate(version, "version")
        Validator(str).is_optional().validate(
            configuration_state_id, "configuration_state_id"
        )
        Validator(str).is_optional().validate(
            configured_properties, "configured_properties"
        )
        Validator(str).is_optional().validate(connection, "connection")
        Validator(str).is_optional().validate(search, "search")

        resolved_config = self._get_resolved_config(
            self._components_properties_options_retrieve_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/capabilities/components/{{component_key}}/properties/{{property_key}}/options/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("component_key", component_key)
            .add_path("property_key", property_key)
            .add_query("configuration_state_id", configuration_state_id)
            .add_query("configured_properties", configured_properties)
            .add_query("connection", connection)
            .add_query("provider", provider)
            .add_query("search", search)
            .add_query("version", version)
            .add_error(401, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            StrategyCapabilityOptionListProjection,
            (
                None
                if response in (b"", "")
                else (
                    StrategyCapabilityOptionListProjection.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        StrategyCapabilityOptionListProjection, response
                    )
                )
            ),
        )

    @cast_models
    def providers_retrieve(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> StrategyCapabilityProviderListProjection:
        """
        Return safe provider metadata without requiring a provider account.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyCapabilityProviderListProjection

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.capabilities.providers_retrieve()
        """

        resolved_config = self._get_resolved_config(
            self._providers_retrieve_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/capabilities/providers/",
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
            StrategyCapabilityProviderListProjection,
            (
                None
                if response in (b"", "")
                else (
                    StrategyCapabilityProviderListProjection.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        StrategyCapabilityProviderListProjection, response
                    )
                )
            ),
        )


class RawCapabilitiesClient:
    """
    Raw-response client for CapabilitiesClient.

    Each method delegates to the matching :class:`CapabilitiesClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: CapabilitiesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def apps_retrieve(
        self,
        *,
        provider: str,
        connection: Optional[str] = SENTINEL,
        cursor: Optional[str] = SENTINEL,
        limit: Optional[int] = SENTINEL,
        search: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[StrategyCapabilityAppListProjection]:
        data = CapabilitiesClient.apps_retrieve(
            self._client,
            provider=provider,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "connection": connection,
                        "cursor": cursor,
                        "limit": limit,
                        "search": search,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def components_retrieve(
        self,
        *,
        kind: CapabilitiesComponentsRetrieveRequestKind,
        provider: str,
        app_key: Optional[str] = SENTINEL,
        connection: Optional[str] = SENTINEL,
        search: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[StrategyCapabilityListProjection]:
        data = CapabilitiesClient.components_retrieve(
            self._client,
            kind=kind,
            provider=provider,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "app_key": app_key,
                        "connection": connection,
                        "search": search,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def components_configuration_retrieve(
        self,
        component_key: str,
        *,
        provider: str,
        version: str,
        connection: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[StrategyCapabilityPropertyListProjection]:
        data = CapabilitiesClient.components_configuration_retrieve(
            self._client,
            component_key,
            provider=provider,
            version=version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"connection": connection}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def components_configuration_bundle_retrieve(
        self,
        component_key: str,
        *,
        connection: str,
        provider: str,
        version: str,
        configuration_state_id: Optional[str] = SENTINEL,
        configured_properties: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[StrategyCapabilityConfigurationBundleProjection]:
        data = CapabilitiesClient.components_configuration_bundle_retrieve(
            self._client,
            component_key,
            connection=connection,
            provider=provider,
            version=version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "configuration_state_id": configuration_state_id,
                        "configured_properties": configured_properties,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def components_properties_options_retrieve(
        self,
        component_key: str,
        property_key: str,
        *,
        provider: str,
        version: str,
        configuration_state_id: Optional[str] = SENTINEL,
        configured_properties: Optional[str] = SENTINEL,
        connection: Optional[str] = SENTINEL,
        search: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[StrategyCapabilityOptionListProjection]:
        data = CapabilitiesClient.components_properties_options_retrieve(
            self._client,
            component_key,
            property_key,
            provider=provider,
            version=version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "configuration_state_id": configuration_state_id,
                        "configured_properties": configured_properties,
                        "connection": connection,
                        "search": search,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def providers_retrieve(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[StrategyCapabilityProviderListProjection]:
        data = CapabilitiesClient.providers_retrieve(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncCapabilitiesClient(CapabilitiesClient):
    """
    Async wrapper for CapabilitiesClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawCapabilitiesClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawCapabilitiesClient(self)

    def apps_retrieve(
        self,
        *,
        provider: str,
        connection: Optional[str] = SENTINEL,
        cursor: Optional[str] = SENTINEL,
        limit: Optional[int] = SENTINEL,
        search: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[StrategyCapabilityAppListProjection]:  # type: ignore[override]
        """
        Return one bounded provider application page.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        provider : str
            Registered Strategy capability adapter key.

        connection : typing.Optional[str]
            Filter or resolve provider options using this organization-owned connection UUID.

        cursor : typing.Optional[str]
            Opaque token for the next page of provider results. Copy the cursor returned for the preceding page.

        limit : typing.Optional[int]
            Maximum number of entries to return on this page, subject to the endpoint's limit.

        search : typing.Optional[str]
            Search text used to match the relevant automation, group, or app names.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyCapabilityAppListProjection

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.capabilities.apps_retrieve(
                provider="provider",
                connection="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                cursor="cursor",
                limit=5,
                search="search",
            )


        asyncio.run(main())
        """
        return to_async(super().apps_retrieve)(
            provider=provider,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "connection": connection,
                        "cursor": cursor,
                        "limit": limit,
                        "search": search,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def components_retrieve(
        self,
        *,
        kind: CapabilitiesComponentsRetrieveRequestKind,
        provider: str,
        app_key: Optional[str] = SENTINEL,
        connection: Optional[str] = SENTINEL,
        search: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[StrategyCapabilityListProjection]:  # type: ignore[override]
        """
        Return component choices filtered by direction and application.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        kind : CapabilitiesComponentsRetrieveRequestKind
            * `event` - event
            * `action` - action

        provider : str
            Registered Strategy capability adapter key.

        app_key : typing.Optional[str]
            Filter component discovery to the app with this provider catalog key.

        connection : typing.Optional[str]
            Filter or resolve provider options using this organization-owned connection UUID.

        search : typing.Optional[str]
            Search text used to match the relevant automation, group, or app names.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyCapabilityListProjection

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi
        from tremi_sdk.types import CapabilitiesComponentsRetrieveRequestKind

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.capabilities.components_retrieve(
                kind="event",
                provider="provider",
                app_key="app_key",
                connection="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                search="search",
            )


        asyncio.run(main())
        """
        return to_async(super().components_retrieve)(
            kind=kind,
            provider=provider,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "app_key": app_key,
                        "connection": connection,
                        "search": search,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def components_configuration_retrieve(
        self,
        component_key: str,
        *,
        provider: str,
        version: str,
        connection: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[StrategyCapabilityPropertyListProjection]:  # type: ignore[override]
        """
        Return property metadata used to build the component form.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        component_key : str
            Provider's component key for this action or trigger. Use the key returned by component discovery.

        provider : str
            Registered Strategy capability adapter key.

        version : str
            Exact provider component version to inspect. Omit it to use the default version offered by the catalog.

        connection : typing.Optional[str]
            Filter or resolve provider options using this organization-owned connection UUID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyCapabilityPropertyListProjection

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.capabilities.components_configuration_retrieve(
                component_key="component_key",
                provider="provider",
                version="version",
                connection="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().components_configuration_retrieve)(
            component_key,
            provider=provider,
            version=version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"connection": connection}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def components_configuration_bundle_retrieve(
        self,
        component_key: str,
        *,
        connection: str,
        provider: str,
        version: str,
        configuration_state_id: Optional[str] = SENTINEL,
        configured_properties: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[StrategyCapabilityConfigurationBundleProjection]:  # type: ignore[override]
        """
        Build one read-only component configuration response.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        component_key : str
            Provider's component key for this action or trigger. Use the key returned by component discovery.

        connection : str
            Filter or resolve provider options using this organization-owned connection UUID.

        provider : str
            Registered Strategy capability adapter key.

        version : str
            Exact provider component version to inspect. Omit it to use the default version offered by the catalog.

        configuration_state_id : typing.Optional[str]
            Provider-issued identifier for the configuration being edited. Forward the state returned by the previous configuration step when requesting dependent properties or options.

        configured_properties : typing.Optional[str]
            JSON-encoded object of already configured capability properties.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyCapabilityConfigurationBundleProjection

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.capabilities.components_configuration_bundle_retrieve(
                component_key="component_key",
                connection="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                provider="provider",
                version="version",
                configuration_state_id="configuration_state_id",
                configured_properties="configured_properties",
            )


        asyncio.run(main())
        """
        return to_async(super().components_configuration_bundle_retrieve)(
            component_key,
            connection=connection,
            provider=provider,
            version=version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "configuration_state_id": configuration_state_id,
                        "configured_properties": configured_properties,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def components_properties_options_retrieve(
        self,
        component_key: str,
        property_key: str,
        *,
        provider: str,
        version: str,
        configuration_state_id: Optional[str] = SENTINEL,
        configured_properties: Optional[str] = SENTINEL,
        connection: Optional[str] = SENTINEL,
        search: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[StrategyCapabilityOptionListProjection]:  # type: ignore[override]
        """
        Return property choices using current upstream property selections.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        component_key : str
            Provider's component key for this action or trigger. Use the key returned by component discovery.

        property_key : str
            Name of the configurable property whose available choices you want to look up. Obtain it from component configuration.

        provider : str
            Registered Strategy capability adapter key.

        version : str
            Exact provider component version to inspect. Omit it to use the default version offered by the catalog.

        configuration_state_id : typing.Optional[str]
            Provider-issued identifier for the configuration being edited. Forward the state returned by the previous configuration step when requesting dependent properties or options.

        configured_properties : typing.Optional[str]
            JSON-encoded object of already configured capability properties.

        connection : typing.Optional[str]
            Filter or resolve provider options using this organization-owned connection UUID.

        search : typing.Optional[str]
            Search text used to match the relevant automation, group, or app names.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyCapabilityOptionListProjection

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.capabilities.components_properties_options_retrieve(
                component_key="component_key",
                property_key="property_key",
                provider="provider",
                version="version",
                configuration_state_id="configuration_state_id",
                configured_properties="configured_properties",
                connection="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                search="search",
            )


        asyncio.run(main())
        """
        return to_async(super().components_properties_options_retrieve)(
            component_key,
            property_key,
            provider=provider,
            version=version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "configuration_state_id": configuration_state_id,
                        "configured_properties": configured_properties,
                        "connection": connection,
                        "search": search,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def providers_retrieve(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[StrategyCapabilityProviderListProjection]:  # type: ignore[override]
        """
        Return safe provider metadata without requiring a provider account.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyCapabilityProviderListProjection

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.capabilities.providers_retrieve()


        asyncio.run(main())
        """
        return to_async(super().providers_retrieve)(request_options=request_options)


class AsyncRawCapabilitiesClient:
    """
    Async raw-response client for AsyncCapabilitiesClient.
    """

    def __init__(self, client: AsyncCapabilitiesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def apps_retrieve(
        self,
        *,
        provider: str,
        connection: Optional[str] = SENTINEL,
        cursor: Optional[str] = SENTINEL,
        limit: Optional[int] = SENTINEL,
        search: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[StrategyCapabilityAppListProjection]:
        data = await AsyncCapabilitiesClient.apps_retrieve(
            self._client,
            provider=provider,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "connection": connection,
                        "cursor": cursor,
                        "limit": limit,
                        "search": search,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def components_retrieve(
        self,
        *,
        kind: CapabilitiesComponentsRetrieveRequestKind,
        provider: str,
        app_key: Optional[str] = SENTINEL,
        connection: Optional[str] = SENTINEL,
        search: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[StrategyCapabilityListProjection]:
        data = await AsyncCapabilitiesClient.components_retrieve(
            self._client,
            kind=kind,
            provider=provider,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "app_key": app_key,
                        "connection": connection,
                        "search": search,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def components_configuration_retrieve(
        self,
        component_key: str,
        *,
        provider: str,
        version: str,
        connection: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[StrategyCapabilityPropertyListProjection]:
        data = await AsyncCapabilitiesClient.components_configuration_retrieve(
            self._client,
            component_key,
            provider=provider,
            version=version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"connection": connection}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def components_configuration_bundle_retrieve(
        self,
        component_key: str,
        *,
        connection: str,
        provider: str,
        version: str,
        configuration_state_id: Optional[str] = SENTINEL,
        configured_properties: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[StrategyCapabilityConfigurationBundleProjection]:
        data = await AsyncCapabilitiesClient.components_configuration_bundle_retrieve(
            self._client,
            component_key,
            connection=connection,
            provider=provider,
            version=version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "configuration_state_id": configuration_state_id,
                        "configured_properties": configured_properties,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def components_properties_options_retrieve(
        self,
        component_key: str,
        property_key: str,
        *,
        provider: str,
        version: str,
        configuration_state_id: Optional[str] = SENTINEL,
        configured_properties: Optional[str] = SENTINEL,
        connection: Optional[str] = SENTINEL,
        search: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[StrategyCapabilityOptionListProjection]:
        data = await AsyncCapabilitiesClient.components_properties_options_retrieve(
            self._client,
            component_key,
            property_key,
            provider=provider,
            version=version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "configuration_state_id": configuration_state_id,
                        "configured_properties": configured_properties,
                        "connection": connection,
                        "search": search,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def providers_retrieve(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[StrategyCapabilityProviderListProjection]:
        data = await AsyncCapabilitiesClient.providers_retrieve(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
