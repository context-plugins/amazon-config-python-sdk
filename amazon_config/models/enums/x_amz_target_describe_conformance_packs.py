from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeConformancePacks(str, Enum):
    STARLING_DOVE_SERVICE_DESCRIBE_CONFORMANCE_PACKS = "StarlingDoveService.DescribeConformancePacks"

    __str__ = str.__str__


XAmzTargetDescribeConformancePacksOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeConformancePacks | str, open_enum_validator(XAmzTargetDescribeConformancePacks)
]
