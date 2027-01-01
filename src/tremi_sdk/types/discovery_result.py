from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .recommendation import Recommendation
from .idea import Idea


class DiscoveryResult(BaseModel):
    """Ranked suggestions and distinct new ideas.

    :param existing: Up to three workspace automations in relevance order.
    :type existing: List[Recommendation]
    :param ideas: Up to two distinct new workflow ideas, most useful first.
    :type ideas: List[Idea]
    """

    existing: List[Recommendation] = Field(
        description="Up to three workspace automations in relevance order."
    )
    ideas: List[Idea] = Field(
        description="Up to two distinct new workflow ideas, most useful first."
    )
