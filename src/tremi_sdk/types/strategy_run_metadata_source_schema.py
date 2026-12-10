from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

StrategyRunMetadataSourceSchemaType = typing.Union[
    typing.Literal["run_metadata"], typing.Any
]


class StrategyRunMetadataSourceSchema(BaseModel):
    """Display one metadata value supplied when a run starts. The key can be chosen before any run exists. Each run supplies its own value.

    :param type: Select caller-supplied run metadata for a contact fallback or automation badge.
    :type type: StrategyRunMetadataSourceSchemaType
    :param metadata_key: Exact, case-sensitive key in the run's metadata object. Choose any nonblank key without brackets or NUL. A missing or blank value is skipped.
    :type metadata_key: str
    """

    type: StrategyRunMetadataSourceSchemaType = Field(
        default="run_metadata",
        description="Select caller-supplied run metadata for a contact fallback or automation badge.",
    )
    metadata_key: str = Field(
        description="Exact, case-sensitive key in the run's metadata object. Choose any nonblank key without brackets or NUL. A missing or blank value is skipped."
    )
