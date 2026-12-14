"""Wire types generated from public-events-schema.json."""

from typing import Annotated, Final, Literal

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field, TypeAdapter

PublicResourceName = Literal["actions", "automation-configurations", "automations", "communication-records", "configured-capabilities", "connections", "organization", "run-dispatches", "run-groups", "runs"]
AUTHENTICATE_TYPE: Final = "authenticate"


def _integer(value):
  """Keep JSON numeric literals strict, including rejection of booleans."""
  if type(value) not in (int, float):
    raise ValueError("Expected a JSON number.")
  return value


def _present(value):
  """An omitted field uses its default. A supplied field must match its schema."""
  if value is None:
    raise ValueError("Unexpected null field.")
  return value


class WireFrame(BaseModel):
  """Apply strict field validation to the documented protocol."""

  model_config = ConfigDict(strict=True)


class AuthenticateFrame(WireFrame):
  """Validate the AuthenticateFrame wire fields."""

  model_config = ConfigDict(extra="forbid")

  api_key: Annotated[str, Field(min_length=1, max_length=128)]
  type: Literal["authenticate"]


class ReadyFrame(WireFrame):
  """Validate the ReadyFrame wire fields."""

  model_config = ConfigDict(extra="forbid")

  type: Literal["ready"]
  version: Annotated[Literal[1], BeforeValidator(_integer)]


class ResourceChangedFrame(WireFrame):
  """Validate the ResourceChangedFrame wire fields."""

  model_config = ConfigDict(extra="forbid")

  id: Annotated[Annotated[str, Field(min_length=1)] | None, BeforeValidator(_present)] = None
  resource: PublicResourceName
  type: Literal["resource.changed"]


class ErrorFrame(WireFrame):
  """Validate the ErrorFrame wire fields."""

  model_config = ConfigDict(extra="forbid")

  code: Literal["authentication_failed", "invalid_message", "unavailable"]
  type: Literal["error"]


server_frame = TypeAdapter(Annotated[ReadyFrame | ResourceChangedFrame | ErrorFrame, Field(discriminator="type")])
