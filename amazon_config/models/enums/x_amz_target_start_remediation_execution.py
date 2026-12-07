from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartRemediationExecution(str, Enum):
    STARLING_DOVE_SERVICE_START_REMEDIATION_EXECUTION = "StarlingDoveService.StartRemediationExecution"

    __str__ = str.__str__


XAmzTargetStartRemediationExecutionOrStr: TypeAlias = Annotated[
    XAmzTargetStartRemediationExecution | str, open_enum_validator(XAmzTargetStartRemediationExecution)
]
