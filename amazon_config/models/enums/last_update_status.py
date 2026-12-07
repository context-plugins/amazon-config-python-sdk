from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LastUpdateStatus(str, Enum):
    """Filters the last updated status type. Valid value FAILED indicates errors while moving data. Valid value
    SUCCEEDED indicates the data was successfully moved. Valid value OUTDATED indicates the data is not the most
    recent."""

    FAILED = "FAILED"
    SUCCEEDED = "SUCCEEDED"
    OUTDATED = "OUTDATED"

    __str__ = str.__str__


LastUpdateStatusOrStr: TypeAlias = Annotated[LastUpdateStatus | str, open_enum_validator(LastUpdateStatus)]
