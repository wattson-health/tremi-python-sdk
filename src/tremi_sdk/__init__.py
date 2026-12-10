from typing import TYPE_CHECKING

from .client import TremiApi as TremiApi, AsyncTremiApi as AsyncTremiApi
from .net.environment import TremiApiEnvironment as TremiApiEnvironment
from .version import __version__ as __version__

if TYPE_CHECKING:
    from .types import (
        SyntheticSdkProbeResponse as SyntheticSdkProbeResponse,
    )

from . import types as _models


def __getattr__(name):
    """Falls back to the lazy ``.types`` registry for any name not re-exported above."""
    try:
        return getattr(_models, name)
    except AttributeError:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}") from None


def __dir__():
    return sorted(set(globals()) | set(dir(_models)))
