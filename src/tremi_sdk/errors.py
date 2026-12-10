# The two transport-failure types are re-exported, not defined here: this module holds the classes
# named for a RESPONSE status, and neither a timeout (FSDK-1585) nor a failed connection
# (FSDK-1573) has one. Importing them keeps `from <sdk>.errors import ...` the one place a caller
# looks for the SDK's error types.
from .net.transport.api_error import (
    ApiConnectionError as ApiConnectionError,
    ApiError as ApiError,
    ApiTimeoutError as ApiTimeoutError,
)
from typing import Any, Dict, Optional, Type


_STATUS_TO_ERROR: Dict[int, Type[ApiError]] = {}


def subclass_for_code(status_code: int) -> Type[ApiError]:
    """Return the typed exception class for an HTTP status code, or ApiError if unmapped."""
    return _STATUS_TO_ERROR.get(status_code, ApiError)
