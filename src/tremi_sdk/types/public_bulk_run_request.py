from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .bulk_run_spacing import BulkRunSpacing
from .bulk_run_row import BulkRunRow


class PublicBulkRunRequest(BaseModel):
    """Accept the last reviewed automation version and an ordered batch of inputs.

    :param group_name: Optional workflow group name; blank uses the workflow name and import time., defaults to None
    :type group_name: str, optional
    :param metadata: Optional caller-chosen keys and JSON values attached to the entire accepted batch., defaults to None
    :type metadata: Dict[str, Any], optional
    :param timezone: IANA timezone used to interpret local dates and times.
    :type timezone: str
    :param spacing: One-time scheduling controls, interpreted before workflow input defaults.
    :type spacing: BulkRunSpacing
    :param rows: Ordered batch entries with each row's selection and scheduling information.
    :type rows: List[BulkRunRow]
    :param automation_version: Numbered, published automation configuration to execute or inspect.
    :type automation_version: int
    """

    group_name: Optional[str] = Field(
        default=None,
        description="Optional workflow group name; blank uses the workflow name and import time.",
    )
    metadata: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Optional caller-chosen keys and JSON values attached to the entire accepted batch.",
    )
    timezone: str = Field(
        description="IANA timezone used to interpret local dates and times."
    )
    spacing: BulkRunSpacing = Field(
        description="One-time scheduling controls, interpreted before workflow input defaults."
    )
    rows: List[BulkRunRow] = Field(
        description="Ordered batch entries with each row's selection and scheduling information."
    )
    automation_version: int = Field(
        description="Numbered, published automation configuration to execute or inspect."
    )
