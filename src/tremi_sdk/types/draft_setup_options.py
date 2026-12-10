from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel
from .recipe_slot import RecipeSlot


class DraftSetupOptions(BaseModel):
    """Read current-org options while finishing an independent workflow draft.

    :param slot: A named resource selection supplied by each receiving organization. connection_slot links provider-owned resources to another selected slot. Component identity restricts event/action choices without copying credentials.
    :type slot: RecipeSlot
    :param bindings: Map from slot names or local aliases to the chosen resource IDs or value sources., defaults to None
    :type bindings: Dict[str, str], optional
    """

    slot: RecipeSlot = Field(
        description="A named resource selection supplied by each receiving organization. connection_slot links provider-owned resources to another selected slot. Component identity restricts event/action choices without copying credentials."
    )
    bindings: Optional[Dict[str, str]] = Field(
        default=None,
        description="Map from slot names or local aliases to the chosen resource IDs or value sources.",
    )
