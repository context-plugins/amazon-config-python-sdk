from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateRemediationExecutionStep(str, Enum):
    """The valid status of the step."""

    SUCCEEDED = "SUCCEEDED"
    PENDING = "PENDING"
    FAILED = "FAILED"
    IN_PROGRESS = "IN_PROGRESS"
    EXITED = "EXITED"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


StateRemediationExecutionStepOrStr: TypeAlias = Annotated[
    StateRemediationExecutionStep | str, open_enum_validator(StateRemediationExecutionStep)
]
