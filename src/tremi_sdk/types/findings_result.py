from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .finding import Finding


class FindingsResult(BaseModel):
    """Additional findings only, in suggested order.

    :param findings: New definitions. An empty list means no further findings are useful.
    :type findings: List[Finding]
    """

    findings: List[Finding] = Field(
        description="New definitions. An empty list means no further findings are useful."
    )
