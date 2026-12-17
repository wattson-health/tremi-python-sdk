from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .incoming_analysis_field import IncomingAnalysisField


class PublicDraftSetupOption(BaseModel):
    """Add known incoming-analysis fields on phone-number choices for Call or Chat.

    :param value: Value supplied for this field, interpreted according to its declared type.
    :type value: str
    :param label: Human-readable name shown beside this resource or choice.
    :type label: str
    :param incoming_analysis_fields: Receiving agent fields for this phone number and requested Call or Chat channel. An empty list means the agent declares no fields. A null value means the definition is unknown. Omitted for other types of choices or channels., defaults to None
    :type incoming_analysis_fields: List[IncomingAnalysisField], optional
    """

    value: str = Field(
        description="Value supplied for this field, interpreted according to its declared type."
    )
    label: str = Field(
        description="Human-readable name shown beside this resource or choice."
    )
    incoming_analysis_fields: Optional[List[IncomingAnalysisField]] = Field(
        default=None,
        description="Receiving agent fields for this phone number and requested Call or Chat channel. An empty list means the agent declares no fields. A null value means the definition is unknown. Omitted for other types of choices or channels.",
    )
