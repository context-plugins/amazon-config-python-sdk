from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """The type of resource type filter to apply. INCLUDE specifies that the list of resource types in the Value field
    will be aggregated and no other resource types will be filtered."""

    INCLUDE = "INCLUDE"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
