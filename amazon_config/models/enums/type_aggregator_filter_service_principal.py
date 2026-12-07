from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAggregatorFilterServicePrincipal(str, Enum):
    """The type of service principal filter to apply. INCLUDE specifies that the list of service principals in the Value
    field will be aggregated and no other service principals will be filtered."""

    INCLUDE = "INCLUDE"

    __str__ = str.__str__


TypeAggregatorFilterServicePrincipalOrStr: TypeAlias = Annotated[
    TypeAggregatorFilterServicePrincipal | str, open_enum_validator(TypeAggregatorFilterServicePrincipal)
]
