from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeRemediationExceptions(str, Enum):
    STARLING_DOVE_SERVICE_DESCRIBE_REMEDIATION_EXCEPTIONS = "StarlingDoveService.DescribeRemediationExceptions"

    __str__ = str.__str__


XAmzTargetDescribeRemediationExceptionsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeRemediationExceptions | str, open_enum_validator(XAmzTargetDescribeRemediationExceptions)
]
