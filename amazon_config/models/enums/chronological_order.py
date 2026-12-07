from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChronologicalOrder(str, Enum):
    """The chronological order for configuration items listed. By default, the results are listed in reverse
    chronological order."""

    REVERSE = "Reverse"
    FORWARD = "Forward"

    __str__ = str.__str__


ChronologicalOrderOrStr: TypeAlias = Annotated[ChronologicalOrder | str, open_enum_validator(ChronologicalOrder)]
