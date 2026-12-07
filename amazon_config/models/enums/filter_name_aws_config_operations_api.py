from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FilterNameAwsConfigOperationsApi(str, Enum):
    """The name of the type of filter. Currently, only recordingScope is supported."""

    RECORDING_SCOPE = "recordingScope"

    __str__ = str.__str__


FilterNameAwsConfigOperationsApiOrStr: TypeAlias = Annotated[
    FilterNameAwsConfigOperationsApi | str, open_enum_validator(FilterNameAwsConfigOperationsApi)
]
