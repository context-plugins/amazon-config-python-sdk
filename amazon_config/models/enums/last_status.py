from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LastStatus(str, Enum):
    """Status of the last attempted delivery."""

    SUCCESS = "Success"
    FAILURE = "Failure"
    NOT_APPLICABLE = "Not_Applicable"

    __str__ = str.__str__


LastStatusOrStr: TypeAlias = Annotated[LastStatus | str, open_enum_validator(LastStatus)]
