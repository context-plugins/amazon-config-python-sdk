from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeConformancePackCompliance(str, Enum):
    STARLING_DOVE_SERVICE_DESCRIBE_CONFORMANCE_PACK_COMPLIANCE = "StarlingDoveService.DescribeConformancePackCompliance"

    __str__ = str.__str__


XAmzTargetDescribeConformancePackComplianceOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeConformancePackCompliance | str, open_enum_validator(XAmzTargetDescribeConformancePackCompliance)
]
