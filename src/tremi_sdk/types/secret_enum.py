from __future__ import annotations
from enum import Enum
from typing import Any


class SecretEnum(Enum):
    """An enumeration representing different categories.

    :cvar FALSE: False
    :vartype FALSE: str
    """

    FALSE = False

    @staticmethod
    def list():
        """Lists all enum values.

        :return: A list of all enum values.
        :rtype: list
        """
        return list(map(lambda x: x.value, SecretEnum._member_map_.values()))
