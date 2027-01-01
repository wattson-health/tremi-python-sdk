from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .sms_step import SmsStep
from .email_step import EmailStep
from .conversation_step import ConversationStep


# fernMode variant type for a shared-component member of StepShape
class StepShape_Sms(SmsStep):
    pass


# fernMode variant type for a shared-component member of StepShape
class StepShape_Email(EmailStep):
    pass


# fernMode variant type for a shared-component member of StepShape
class StepShape_Call(ConversationStep):
    pass


# Union type for StepShape
# Pydantic will attempt to validate against each type in order
StepShape = Union[SmsStep, EmailStep, ConversationStep]
# TypeAdapter for runtime validation of StepShape
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

StepShape_adapter = TypeAdapter(StepShape)
