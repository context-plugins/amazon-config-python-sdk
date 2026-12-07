from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeAggregateComplianceByConformancePacks(str, Enum):
    STARLING_DOVE_SERVICE_DESCRIBE_AGGREGATE_COMPLIANCE_BY_CONFORMANCE_PACKS = "StarlingDoveService.DescribeAggregateComplianceByConformancePacks"

    __str__ = str.__str__


XAmzTargetDescribeAggregateComplianceByConformancePacksOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeAggregateComplianceByConformancePacks | str,
    open_enum_validator(XAmzTargetDescribeAggregateComplianceByConformancePacks),
]
