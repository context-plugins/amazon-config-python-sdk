from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEvaluationStatus(str, Enum):
    """The status of an execution. The valid values are In_Progress, Succeeded or Failed."""

    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"
    SUCCEEDED = "SUCCEEDED"

    __str__ = str.__str__


StatusEvaluationStatusOrStr: TypeAlias = Annotated[
    StatusEvaluationStatus | str, open_enum_validator(StatusEvaluationStatus)
]
