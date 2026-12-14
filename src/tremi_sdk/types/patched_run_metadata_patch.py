from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel


class PatchedRunMetadataPatch(BaseModel):
    """Carry the metadata updates that will replace the supplied top-level values.

    :param metadata: Caller-chosen keys and JSON values. Each supplied value replaces its prior value., defaults to None
    :type metadata: Dict[str, Any], optional
    """

    metadata: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Caller-chosen keys and JSON values. Each supplied value replaces its prior value.",
    )
