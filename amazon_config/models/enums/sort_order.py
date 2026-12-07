from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortOrder(str, Enum):
    """Determines the order in which conformance pack compliance scores are sorted. Either in ascending or descending
    order. By default, conformance pack compliance scores are sorted in alphabetical order by name of the conformance
    pack. Conformance pack compliance scores are sorted in reverse alphabetical order if you enter DESCENDING. You can
    sort conformance pack compliance scores by the numerical value of the compliance score by entering SCORE in the
    SortBy action. When compliance scores are sorted by SCORE, conformance packs with a compliance score of
    INSUFFICIENT_DATA will be last when sorting"""

    ASCENDING = "ASCENDING"
    DESCENDING = "DESCENDING"

    __str__ = str.__str__


SortOrderOrStr: TypeAlias = Annotated[SortOrder | str, open_enum_validator(SortOrder)]
