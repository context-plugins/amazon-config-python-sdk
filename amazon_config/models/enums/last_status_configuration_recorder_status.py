from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LastStatusConfigurationRecorderStatus(str, Enum):
    """The status of the latest recording event processed by the recorder."""

    PENDING = "Pending"
    SUCCESS = "Success"
    FAILURE = "Failure"
    NOT_APPLICABLE = "NotApplicable"

    __str__ = str.__str__


LastStatusConfigurationRecorderStatusOrStr: TypeAlias = Annotated[
    LastStatusConfigurationRecorderStatus | str, open_enum_validator(LastStatusConfigurationRecorderStatus)
]
