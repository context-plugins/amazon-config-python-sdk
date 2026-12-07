from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FilterName(str, Enum):
    """The name of the filter. Currently, only provider is supported."""

    PROVIDER = "provider"

    __str__ = str.__str__


FilterNameOrStr: TypeAlias = Annotated[FilterName | str, open_enum_validator(FilterName)]
