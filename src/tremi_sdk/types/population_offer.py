from __future__ import annotations
import typing
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .use_enum import UseEnum
from .field_source import FieldSource
from .fact_source import FactSource


# fernMode variant type for a shared-component member of PopulationOfferSource
class PopulationOfferSource_Field(FieldSource):
    pass


# fernMode variant type for a shared-component member of PopulationOfferSource
class PopulationOfferSource_Fact(FactSource):
    pass


# Union type for PopulationOfferSource
# Pydantic will attempt to validate against each type in order
PopulationOfferSource = Union[FieldSource, FactSource]
# TypeAdapter for runtime validation of PopulationOfferSource
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PopulationOfferSource_adapter = TypeAdapter(PopulationOfferSource)


PopulationOfferConversion = typing.Union[
    typing.Literal["firstName", "lastName"], typing.Any
]


class PopulationOffer(BaseModel):
    """One usable qualified source, never a converted or observed private value.

    :param source: Qualified or supplied source.
    :type source: PopulationOfferSource
    :param use: use
    :type use: UseEnum
    :param uncertain: Whether this offer can only be reviewed.
    :type uncertain: bool
    :param reason: Explanation when supplied., defaults to None
    :type reason: str, optional
    :param conversion: Optional closed name-part conversion., defaults to None
    :type conversion: PopulationOfferConversion, optional
    :param saved: User-facing indication of a confirmed relationship., defaults to None
    :type saved: bool, optional
    """

    source: PopulationOfferSource = Field(description="Qualified or supplied source.")
    use: UseEnum
    uncertain: bool = Field(description="Whether this offer can only be reviewed.")
    reason: Optional[str] = Field(
        default=None, description="Explanation when supplied."
    )
    conversion: Optional[PopulationOfferConversion] = Field(
        default=None, description="Optional closed name-part conversion."
    )
    saved: Optional[bool] = Field(
        default=None, description="User-facing indication of a confirmed relationship."
    )
