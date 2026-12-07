from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeRemediationExecutionStatus(str, Enum):
    STARLING_DOVE_SERVICE_DESCRIBE_REMEDIATION_EXECUTION_STATUS = "StarlingDoveService.DescribeRemediationExecutionStatus"

    __str__ = str.__str__


XAmzTargetDescribeRemediationExecutionStatusOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeRemediationExecutionStatus | str,
    open_enum_validator(XAmzTargetDescribeRemediationExecutionStatus),
]
