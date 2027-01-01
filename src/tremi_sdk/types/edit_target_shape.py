from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .add_edit import AddEdit
from .existing_edit import ExistingEdit


# fernMode variant type for a shared-component member of EditTargetShape
class EditTargetShape_Add(AddEdit):
    pass


# fernMode variant type for a shared-component member of EditTargetShape
class EditTargetShape_Replace(ExistingEdit):
    pass


# Union type for EditTargetShape
# Pydantic will attempt to validate against each type in order
EditTargetShape = Union[AddEdit, ExistingEdit]
# TypeAdapter for runtime validation of EditTargetShape
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

EditTargetShape_adapter = TypeAdapter(EditTargetShape)
