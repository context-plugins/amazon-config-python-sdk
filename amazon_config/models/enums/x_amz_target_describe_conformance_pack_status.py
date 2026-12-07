from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeConformancePackStatus(str, Enum):
    STARLING_DOVE_SERVICE_DESCRIBE_CONFORMANCE_PACK_STATUS = "StarlingDoveService.DescribeConformancePackStatus"

    __str__ = str.__str__


XAmzTargetDescribeConformancePackStatusOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeConformancePackStatus | str, open_enum_validator(XAmzTargetDescribeConformancePackStatus)
]
