from typing import Any, Optional, cast as _typing_cast, Dict, List, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.recipes_slot_options_create_forbidden_response import (
    RecipesSlotOptionsCreateForbiddenResponse_adapter,
)
from ..types.recipes_slot_options_create_bad_request_response import (
    RecipesSlotOptionsCreateBadRequestResponse_adapter,
)
from ..types.recipes_prepare_create_forbidden_response import (
    RecipesPrepareCreateForbiddenResponse_adapter,
)
from ..types.recipes_prepare_create_bad_request_response import (
    RecipesPrepareCreateBadRequestResponse_adapter,
)
from ..types.recipes_create_forbidden_response import (
    RecipesCreateForbiddenResponse_adapter,
)
from ..types.recipes_create_bad_request_response import (
    RecipesCreateBadRequestResponse_adapter,
)
from ..types import (
    ApiErrorDetail,
    PublicApiSuspensionError,
    PublicAutomationDetail,
    RecipePrepared,
    RecipesCreateBadRequestResponse,
    RecipesCreateForbiddenResponse,
    RecipeSetupChoices,
    RecipeSlotOption,
    RecipeSlotOptionsRequest,
    RecipesPrepareCreateBadRequestResponse,
    RecipesPrepareCreateForbiddenResponse,
    RecipesSlotOptionsCreateBadRequestResponse,
    RecipesSlotOptionsCreateForbiddenResponse,
    StrategyRecipe,
    StrategyRecipeCopy,
    StrategyRecipeList,
    StrategyRecipePrepare,
)
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import TremiApiEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class RecipesClient(BaseService):
    """
    Fern-style resource client for RecipesClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._strategy_recipe_list_config: SdkConfig = {}
        self._strategy_recipe_retrieve_config: SdkConfig = {}
        self._create_config: SdkConfig = {}
        self._prepare_create_config: SdkConfig = {}
        self._slot_options_create_config: SdkConfig = {}

    def set_strategy_recipe_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for strategy_recipe_list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._strategy_recipe_list_config = config
        return self

    def set_strategy_recipe_retrieve_config(self, config: SdkConfig):
        """
        Sets method-level configuration for strategy_recipe_retrieve.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._strategy_recipe_retrieve_config = config
        return self

    def set_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._create_config = config
        return self

    def set_prepare_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for prepare_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._prepare_create_config = config
        return self

    def set_slot_options_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for slot_options_create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._slot_options_create_config = config
        return self

    @property
    def with_raw_response(self) -> "RawRecipesClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawRecipesClient(self)

    @cast_models
    def strategy_recipe_list(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> StrategyRecipeList:
        """
        Browse published recipes your organization can use to build an automation.

        Minimum key scope is **Read**.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyRecipeList

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.recipes.strategy_recipe_list()
        """

        resolved_config = self._get_resolved_config(
            self._strategy_recipe_list_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/recipes/",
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
            StrategyRecipeList,
            (
                None
                if response in (b"", "")
                else (
                    StrategyRecipeList.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(StrategyRecipeList, response)
                )
            ),
        )

    @cast_models
    def strategy_recipe_retrieve(
        self, recipe_key: str, *, request_options: Optional[RequestOptions] = None
    ) -> StrategyRecipe:
        """
        Read the current published version of a recipe available to your organization. The response includes its key, version, name, category and a `document` with the automation template, setup slots and provenance. Use the key and version when finding compatible resources, previewing bindings or creating a draft.

        Minimum key scope is **Read**.

        Parameters
        ----------
        recipe_key : str
            Stable key of the automation recipe. Obtain it from the recipes list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyRecipe

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.recipes.strategy_recipe_retrieve(
            recipe_key="recipe_key",
        )
        """

        Validator(str).validate(recipe_key, "recipe_key")

        resolved_config = self._get_resolved_config(
            self._strategy_recipe_retrieve_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/recipes/{{recipe_key}}/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("recipe_key", recipe_key)
            .add_error(401, ApiErrorDetail)
            .add_error(404, ApiErrorDetail)
            .add_error(406, ApiErrorDetail)
            .add_error(429, ApiErrorDetail)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            StrategyRecipe,
            (
                None
                if response in (b"", "")
                else (
                    StrategyRecipe.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(StrategyRecipe, response)
                )
            ),
        )

    @cast_models
    def create(
        self,
        recipe_key: str,
        *,
        version: int,
        bindings: Optional[Dict[str, str]] = SENTINEL,
        setup: Optional[RecipeSetupChoices] = SENTINEL,
        creation_key: Optional[str] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PublicAutomationDetail:
        """
        Create an independent organization draft after binding validation.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        recipe_key : str
            Stable key of the automation recipe. Obtain it from the recipes list.

        version : int
            Version number of the selected configuration, component, or recipe.

        bindings : typing.Optional[typing.Dict[str, str]]
            Map from slot names or local aliases to the chosen resource IDs or value sources.

        setup : typing.Optional[RecipeSetupChoices]
            Optional setup answers accepted by recipe preparation and explicit copy.

        creation_key : typing.Optional[str]
            Caller-generated UUID used to retry creation of the same draft without creating duplicates.

        name : typing.Optional[str]
            Display name used to identify the selected resource to a person.

        description : typing.Optional[str]
            Human-readable explanation displayed with this resource in the catalog or dashboard.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicAutomationDetail

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.recipes.create(
            recipe_key="recipe_key",
            version=2,
        )
        """

        Validator(str).validate(recipe_key, "recipe_key")

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = StrategyRecipeCopy(
            version=version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "bindings": bindings,
                        "setup": setup,
                        "creation_key": creation_key,
                        "name": name,
                        "description": description,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(StrategyRecipeCopy).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/recipes/{{recipe_key}}/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("recipe_key", recipe_key)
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
            PublicAutomationDetail,
            (
                None
                if response in (b"", "")
                else (
                    PublicAutomationDetail.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PublicAutomationDetail, response)
                )
            ),
        )

    @cast_models
    def prepare_create(
        self,
        recipe_key: str,
        *,
        version: int,
        bindings: Optional[Dict[str, str]] = SENTINEL,
        setup: Optional[RecipeSetupChoices] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> RecipePrepared:
        """
        Validate the selected version and every organization-owned binding.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        recipe_key : str
            Stable key of the automation recipe. Obtain it from the recipes list.

        version : int
            Version number of the selected configuration, component, or recipe.

        bindings : typing.Optional[typing.Dict[str, str]]
            Map from slot names or local aliases to the chosen resource IDs or value sources.

        setup : typing.Optional[RecipeSetupChoices]
            Optional setup answers accepted by recipe preparation and explicit copy.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RecipePrepared

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.recipes.prepare_create(
            recipe_key="recipe_key",
            version=3,
        )
        """

        Validator(str).validate(recipe_key, "recipe_key")

        resolved_config = self._get_resolved_config(
            self._prepare_create_config, request_options
        )

        request_body = StrategyRecipePrepare(
            version=version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"bindings": bindings, "setup": setup}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(StrategyRecipePrepare).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/recipes/{{recipe_key}}/prepare/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("recipe_key", recipe_key)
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
            RecipePrepared,
            (
                None
                if response in (b"", "")
                else (
                    RecipePrepared.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(RecipePrepared, response)
                )
            ),
        )

    @cast_models
    def slot_options_create(
        self,
        recipe_key: str,
        *,
        version: int,
        slot: str,
        bindings: Optional[Dict[str, str]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> List[RecipeSlotOption]:
        """
        Resolve dependencies using the same scoped choices as preparation.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        recipe_key : str
            Stable key of the automation recipe. Obtain it from the recipes list.

        version : int
            Version number of the selected configuration, component, or recipe.

        slot : str
            Definition of the configurable input, connection or resource choice.

        bindings : typing.Optional[typing.Dict[str, str]]
            Map from slot names or local aliases to the chosen resource IDs or value sources.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RecipeSlotOption]

        Examples
        --------
        from tremi_sdk import TremiApi

        client = TremiApi(
            token="YOUR_TOKEN",
        )
        client.recipes.slot_options_create(
            recipe_key="recipe_key",
            version=6,
            slot="slot",
        )
        """

        Validator(str).validate(recipe_key, "recipe_key")

        resolved_config = self._get_resolved_config(
            self._slot_options_create_config, request_options
        )

        request_body = RecipeSlotOptionsRequest(
            version=version,
            slot=slot,
            **dict[str, Any](
                {k: v for k, v in {"bindings": bindings}.items() if v is not SENTINEL}
            ),
        )
        Validator(RecipeSlotOptionsRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or TremiApiEnvironment.DEFAULT.url}/api/public/v1/recipes/{{recipe_key}}/slot-options/",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_path("recipe_key", recipe_key)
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
            List[RecipeSlotOption],
            (
                [
                    RecipeSlotOption.model_validate(item)
                    for item in (response if isinstance(response, list) else [])
                ]
                if should_validate_response(resolved_config)
                else construct_lenient(
                    List[RecipeSlotOption],
                    (response if isinstance(response, list) else []),
                )
            ),
        )


class RawRecipesClient:
    """
    Raw-response client for RecipesClient.

    Each method delegates to the matching :class:`RecipesClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: RecipesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def strategy_recipe_list(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[StrategyRecipeList]:
        data = RecipesClient.strategy_recipe_list(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def strategy_recipe_retrieve(
        self, recipe_key: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[StrategyRecipe]:
        data = RecipesClient.strategy_recipe_retrieve(
            self._client, recipe_key, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def create(
        self,
        recipe_key: str,
        *,
        version: int,
        bindings: Optional[Dict[str, str]] = SENTINEL,
        setup: Optional[RecipeSetupChoices] = SENTINEL,
        creation_key: Optional[str] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicAutomationDetail]:
        data = RecipesClient.create(
            self._client,
            recipe_key,
            version=version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "bindings": bindings,
                        "setup": setup,
                        "creation_key": creation_key,
                        "name": name,
                        "description": description,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def prepare_create(
        self,
        recipe_key: str,
        *,
        version: int,
        bindings: Optional[Dict[str, str]] = SENTINEL,
        setup: Optional[RecipeSetupChoices] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RecipePrepared]:
        data = RecipesClient.prepare_create(
            self._client,
            recipe_key,
            version=version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"bindings": bindings, "setup": setup}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def slot_options_create(
        self,
        recipe_key: str,
        *,
        version: int,
        slot: str,
        bindings: Optional[Dict[str, str]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[List[RecipeSlotOption]]:
        data = RecipesClient.slot_options_create(
            self._client,
            recipe_key,
            version=version,
            slot=slot,
            **dict[str, Any](
                {k: v for k, v in {"bindings": bindings}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncRecipesClient(RecipesClient):
    """
    Async wrapper for RecipesClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawRecipesClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawRecipesClient(self)

    def strategy_recipe_list(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[StrategyRecipeList]:  # type: ignore[override]
        """
        Browse published recipes your organization can use to build an automation.

        Minimum key scope is **Read**.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyRecipeList

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.recipes.strategy_recipe_list()


        asyncio.run(main())
        """
        return to_async(super().strategy_recipe_list)(request_options=request_options)

    def strategy_recipe_retrieve(
        self, recipe_key: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[StrategyRecipe]:  # type: ignore[override]
        """
        Read the current published version of a recipe available to your organization. The response includes its key, version, name, category and a `document` with the automation template, setup slots and provenance. Use the key and version when finding compatible resources, previewing bindings or creating a draft.

        Minimum key scope is **Read**.

        Parameters
        ----------
        recipe_key : str
            Stable key of the automation recipe. Obtain it from the recipes list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StrategyRecipe

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.recipes.strategy_recipe_retrieve(
                recipe_key="recipe_key",
            )


        asyncio.run(main())
        """
        return to_async(super().strategy_recipe_retrieve)(
            recipe_key, request_options=request_options
        )

    def create(
        self,
        recipe_key: str,
        *,
        version: int,
        bindings: Optional[Dict[str, str]] = SENTINEL,
        setup: Optional[RecipeSetupChoices] = SENTINEL,
        creation_key: Optional[str] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PublicAutomationDetail]:  # type: ignore[override]
        """
        Create an independent organization draft after binding validation.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        recipe_key : str
            Stable key of the automation recipe. Obtain it from the recipes list.

        version : int
            Version number of the selected configuration, component, or recipe.

        bindings : typing.Optional[typing.Dict[str, str]]
            Map from slot names or local aliases to the chosen resource IDs or value sources.

        setup : typing.Optional[RecipeSetupChoices]
            Optional setup answers accepted by recipe preparation and explicit copy.

        creation_key : typing.Optional[str]
            Caller-generated UUID used to retry creation of the same draft without creating duplicates.

        name : typing.Optional[str]
            Display name used to identify the selected resource to a person.

        description : typing.Optional[str]
            Human-readable explanation displayed with this resource in the catalog or dashboard.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicAutomationDetail

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.recipes.create(
                recipe_key="recipe_key",
                version=2,
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            recipe_key,
            version=version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "bindings": bindings,
                        "setup": setup,
                        "creation_key": creation_key,
                        "name": name,
                        "description": description,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def prepare_create(
        self,
        recipe_key: str,
        *,
        version: int,
        bindings: Optional[Dict[str, str]] = SENTINEL,
        setup: Optional[RecipeSetupChoices] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[RecipePrepared]:  # type: ignore[override]
        """
        Validate the selected version and every organization-owned binding.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        recipe_key : str
            Stable key of the automation recipe. Obtain it from the recipes list.

        version : int
            Version number of the selected configuration, component, or recipe.

        bindings : typing.Optional[typing.Dict[str, str]]
            Map from slot names or local aliases to the chosen resource IDs or value sources.

        setup : typing.Optional[RecipeSetupChoices]
            Optional setup answers accepted by recipe preparation and explicit copy.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RecipePrepared

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.recipes.prepare_create(
                recipe_key="recipe_key",
                version=3,
            )


        asyncio.run(main())
        """
        return to_async(super().prepare_create)(
            recipe_key,
            version=version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"bindings": bindings, "setup": setup}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def slot_options_create(
        self,
        recipe_key: str,
        *,
        version: int,
        slot: str,
        bindings: Optional[Dict[str, str]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[List[RecipeSlotOption]]:  # type: ignore[override]
        """
        Resolve dependencies using the same scoped choices as preparation.

        Minimum key scope is **Read/Run/Create**.

        Parameters
        ----------
        recipe_key : str
            Stable key of the automation recipe. Obtain it from the recipes list.

        version : int
            Version number of the selected configuration, component, or recipe.

        slot : str
            Definition of the configurable input, connection or resource choice.

        bindings : typing.Optional[typing.Dict[str, str]]
            Map from slot names or local aliases to the chosen resource IDs or value sources.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RecipeSlotOption]

        Examples
        --------
        import asyncio

        from tremi_sdk import AsyncTremiApi

        client = AsyncTremiApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.recipes.slot_options_create(
                recipe_key="recipe_key",
                version=6,
                slot="slot",
            )


        asyncio.run(main())
        """
        return to_async(super().slot_options_create)(
            recipe_key,
            version=version,
            slot=slot,
            **dict[str, Any](
                {k: v for k, v in {"bindings": bindings}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )


class AsyncRawRecipesClient:
    """
    Async raw-response client for AsyncRecipesClient.
    """

    def __init__(self, client: AsyncRecipesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def strategy_recipe_list(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[StrategyRecipeList]:
        data = await AsyncRecipesClient.strategy_recipe_list(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def strategy_recipe_retrieve(
        self, recipe_key: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[StrategyRecipe]:
        data = await AsyncRecipesClient.strategy_recipe_retrieve(
            self._client, recipe_key, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create(
        self,
        recipe_key: str,
        *,
        version: int,
        bindings: Optional[Dict[str, str]] = SENTINEL,
        setup: Optional[RecipeSetupChoices] = SENTINEL,
        creation_key: Optional[str] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PublicAutomationDetail]:
        data = await AsyncRecipesClient.create(
            self._client,
            recipe_key,
            version=version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "bindings": bindings,
                        "setup": setup,
                        "creation_key": creation_key,
                        "name": name,
                        "description": description,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def prepare_create(
        self,
        recipe_key: str,
        *,
        version: int,
        bindings: Optional[Dict[str, str]] = SENTINEL,
        setup: Optional[RecipeSetupChoices] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RecipePrepared]:
        data = await AsyncRecipesClient.prepare_create(
            self._client,
            recipe_key,
            version=version,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"bindings": bindings, "setup": setup}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def slot_options_create(
        self,
        recipe_key: str,
        *,
        version: int,
        slot: str,
        bindings: Optional[Dict[str, str]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[List[RecipeSlotOption]]:
        data = await AsyncRecipesClient.slot_options_create(
            self._client,
            recipe_key,
            version=version,
            slot=slot,
            **dict[str, Any](
                {k: v for k, v in {"bindings": bindings}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
