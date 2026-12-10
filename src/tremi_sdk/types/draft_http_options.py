from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .body_format_enum import BodyFormatEnum
from .draft_resource_reference import DraftResourceReference

# Union type for DraftHttpOptionsConnectionId
# Pydantic will attempt to validate against each type in order
DraftHttpOptionsConnectionId = Union[str, DraftResourceReference]
# TypeAdapter for runtime validation of DraftHttpOptionsConnectionId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DraftHttpOptionsConnectionId_adapter = TypeAdapter(DraftHttpOptionsConnectionId)


class DraftHttpOptions(BaseModel):
    """Keep a recipe's HTTP credential selection explicit until account setup.

    :param body_format: body_format, defaults to None
    :type body_format: BodyFormatEnum, optional
    :param connection_id: UUID of the saved provider connection that authorizes this operation., defaults to None
    :type connection_id: DraftHttpOptionsConnectionId, optional
    :param success_codes: HTTP response status codes or ranges that count as a successful action., defaults to None
    :type success_codes: str, optional
    :param idempotency_header: HTTP header name used to forward a stable request key to the destination., defaults to None
    :type idempotency_header: str, optional
    """

    body_format: Optional[BodyFormatEnum] = Field(default=None)
    connection_id: Optional[DraftHttpOptionsConnectionId] = Field(
        default=None,
        description="UUID of the saved provider connection that authorizes this operation.",
    )
    success_codes: Optional[str] = Field(
        default=None,
        description="HTTP response status codes or ranges that count as a successful action.",
    )
    idempotency_header: Optional[str] = Field(
        default=None,
        description="HTTP header name used to forward a stable request key to the destination.",
    )
