from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortBy(str, Enum):
    """Sorts your conformance pack compliance scores in either ascending or descending order, depending on SortOrder. By
    default, conformance pack compliance scores are sorted in alphabetical order by name of the conformance pack. Enter
    SCORE, to sort conformance pack compliance scores by the numerical value of the compliance score."""

    SCORE = "SCORE"

    __str__ = str.__str__


SortByOrStr: TypeAlias = Annotated[SortBy | str, open_enum_validator(SortBy)]
