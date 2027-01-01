from __future__ import annotations
from enum import Enum
from typing import Any


class ContractVersionEnum(int, Enum):
    """An enumeration representing different categories.

    :cvar _2: 2
    :vartype _2: int
    """

    _2 = 2

    @staticmethod
    def list():
        """Lists all enum values.

        :return: A list of all enum values.
        :rtype: list
        """
        return list(map(lambda x: x.value, ContractVersionEnum._member_map_.values()))
