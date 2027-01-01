from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .population_column import PopulationColumn
from .population_row import PopulationRow


class PopulateResult(BaseModel):
    """Compact collection associations or per-row form offers, without record values.

    :param columns: Collection preview associations. Empty for form scope.
    :type columns: List[PopulationColumn]
    :param rows: Form rows in request order. Empty for collection preview.
    :type rows: List[PopulationRow]
    """

    columns: List[PopulationColumn] = Field(
        description="Collection preview associations. Empty for form scope."
    )
    rows: List[PopulationRow] = Field(
        description="Form rows in request order. Empty for collection preview."
    )
