from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .public_bulk_run_preview_row import PublicBulkRunPreviewRow


class PublicBulkRunPreview(BaseModel):
    """Show whether the complete batch can be submitted.

    :param valid: Whether the submitted values passed the documented validation checks.
    :type valid: bool
    :param metadata: The batch-level JSON metadata included in this preview. On submission, they are stored on the group., defaults to None
    :type metadata: Dict[str, Any], optional
    :param errors: Validation problems that prevent this item or request from being accepted.
    :type errors: List[str]
    :param rows: Ordered batch entries with each row's selection and scheduling information.
    :type rows: List[PublicBulkRunPreviewRow]
    """

    valid: bool = Field(
        description="Whether the submitted values passed the documented validation checks."
    )
    metadata: Optional[Dict[str, Any]] = Field(
        default=None,
        description="The batch-level JSON metadata included in this preview. On submission, they are stored on the group.",
    )
    errors: List[str] = Field(
        description="Validation problems that prevent this item or request from being accepted."
    )
    rows: List[PublicBulkRunPreviewRow] = Field(
        description="Ordered batch entries with each row's selection and scheduling information."
    )
