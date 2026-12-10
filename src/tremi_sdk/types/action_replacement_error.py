from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_error import BaseError
from .utils.base_model import BaseModel


# Pydantic validation model for ActionReplacementError
class ActionReplacementErrorData(BaseModel):
    """Safe validation feedback locates missing data without echoing its values.

    :param detail: Explanation of the request failure in a form suitable for display or logging.
    :type detail: str
    :param field_errors: Validation messages indexed by the field that needs correction., defaults to None
    :type field_errors: List[Dict[str, str]], optional
    """

    detail: str = Field(
        description="Explanation of the request failure in a form suitable for display or logging."
    )
    field_errors: Optional[List[Dict[str, str]]] = Field(
        default=None,
        description="Validation messages indexed by the field that needs correction.",
    )


# Error exception class
class ActionReplacementError(BaseError):
    """Safe validation feedback locates missing data without echoing its values.

    :param detail: Explanation of the request failure in a form suitable for display or logging.
    :type detail: str
    :param field_errors: Validation messages indexed by the field that needs correction., defaults to None
    :type field_errors: List[Dict[str, str]], optional
    """

    _model_class = ActionReplacementErrorData
