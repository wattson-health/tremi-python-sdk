from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .scope_enum import ScopeEnum


class AccessKeyIdentity(BaseModel):
    """Describe the key used on the request without exposing its credential.

    :param name: Label assigned to this key in organization settings.
    :type name: str
    :param scope: * `read` - Read * `read_run` - Read/Run * `read_run_create` - Read/Run/Create
    :type scope: ScopeEnum
    :param expires_at: Instant at which this key stops authenticating, or null if it has no expiry.
    :type expires_at: str
    """

    name: str = Field(
        description="Label assigned to this key in organization settings."
    )
    scope: ScopeEnum = Field(
        description="* `read` - Read * `read_run` - Read/Run * `read_run_create` - Read/Run/Create"
    )
    expires_at: Optional[str] = Field(
        description="Instant at which this key stops authenticating, or null if it has no expiry."
    )
