"""Select the Tremi API origin for one resolved credential."""

import re
from collections.abc import Mapping
from ipaddress import ip_address
from urllib.parse import urlsplit, urlunsplit

from .net.environment import TremiApiEnvironment

_ORIGINS = {
  "local": "http://localhost:8000",
  "staging": "https://staging.tremi.ai",
  "live": TremiApiEnvironment.DEFAULT.value,
}
_CREDENTIAL = re.compile(r"wk_(local|staging|live)_[0-9a-fA-F]{32}_[A-Za-z0-9_-]{43}")
_AUTHORITY = re.compile(r"https?://([a-z0-9.-]+|\[[a-f0-9:.]+\])(?::[0-9]+)?/?", re.IGNORECASE)


class TremiConfigurationError(ValueError):
  """An SDK credential or destination is invalid for the selected deployment."""


def authorization_header(headers: Mapping[str, str]) -> str | None:
  """Use the last Authorization value, matching Fern's case-insensitive header merge."""
  authorization = None
  for name, value in headers.items():
    if name.lower() == "authorization":
      authorization = value
  return authorization


def bearer_token(authorization: str | None) -> str | None:
  """Extract a valid bearer value before the transport normalizes header whitespace."""
  authorization = authorization or ""
  if any(character in authorization for character in "\r\n\0"):
    # HTTP libraries can include rejected header values in their errors.
    raise TremiConfigurationError("Invalid Tremi authorization header.")
  match = re.fullmatch(r"[ \t]*bearer[ \t](.*)", authorization, re.IGNORECASE)
  if match:
    return match[1]
  if "wk_" in authorization.lower() or authorization.strip().lower() == "bearer":
    raise TremiConfigurationError("Invalid Tremi authorization header.")
  return None


def normalize_origin(value: str) -> str:
  """Accept a bare HTTPS or loopback HTTP origin and canonicalize its authority."""
  message = "Expected an HTTPS API origin or a loopback HTTP origin."
  if not _AUTHORITY.fullmatch(value):
    raise TremiConfigurationError(message)
  try:
    url = urlsplit(value)
    host, port = url.hostname, url.port
    if not host or ".." in host or port == 0:
      raise ValueError
    loopback = host == "localhost"
    if ":" in host or re.fullmatch(r"[0-9.]+", host):
      address = ip_address(host)
      host = f"[{address.compressed}]" if address.version == 6 else address.compressed
      loopback = address.is_loopback
  except ValueError:
    raise TremiConfigurationError(message) from None

  if url.scheme == "http" and not loopback:
    raise TremiConfigurationError(message)
  authority = (
    host
    if port is None or (url.scheme, port) in {("http", 80), ("https", 443)}
    else f"{host}:{port}"
  )
  return f"{url.scheme}://{authority}"


def resolve_api_origin(token: str | None, explicit_origin: str | TremiApiEnvironment | None) -> str:
  """Require a deployment prefix on every bearer and pin hosted keys to their origin."""
  inferred = None
  if token is not None:
    credential = _CREDENTIAL.fullmatch(token)
    if not credential:
      raise TremiConfigurationError("Invalid Tremi API key format.")
    inferred = _ORIGINS[credential[1]]

  if explicit_origin is not None:
    origin = normalize_origin(
      explicit_origin.value if isinstance(explicit_origin, TremiApiEnvironment) else explicit_origin
    )
    if inferred and inferred != _ORIGINS["local"] and origin != inferred:
      raise TremiConfigurationError("The API origin does not match the Tremi key environment.")
    return origin
  return inferred or _ORIGINS["live"]


def with_api_origin(url: str, origin: str) -> str:
  """Preserve the generated operation path and query when applying an inferred origin."""
  operation = urlsplit(url)
  target = urlsplit(origin)
  return urlunsplit((target.scheme, target.netloc, operation.path, operation.query, ""))
