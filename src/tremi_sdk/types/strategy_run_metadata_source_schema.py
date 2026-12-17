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
    """Display the current string value of one caller-owned metadata key. The key can be chosen before any run exists. Each run supplies its own value.

    :param type: Select caller-supplied run metadata for a contact fallback or automation badge.
    :type type: StrategyRunMetadataSourceSchemaType
    :param metadata_key: Exact, case-sensitive top-level key in this run's metadata. Choose a nonblank key without NUL. Missing, blank and non-string values are skipped.
    :type metadata_key: str
    """

    type: StrategyRunMetadataSourceSchemaType = Field(
        default="run_metadata",
        description="Select caller-supplied run metadata for a contact fallback or automation badge.",
    )
    metadata_key: str = Field(
        description="Exact, case-sensitive top-level key in this run's metadata. Choose a nonblank key without NUL. Missing, blank and non-string values are skipped."
    )
