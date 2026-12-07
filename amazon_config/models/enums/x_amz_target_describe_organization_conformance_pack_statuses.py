from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeOrganizationConformancePackStatuses(str, Enum):
    STARLING_DOVE_SERVICE_DESCRIBE_ORGANIZATION_CONFORMANCE_PACK_STATUSES = "StarlingDoveService.DescribeOrganizationConformancePackStatuses"

    __str__ = str.__str__


XAmzTargetDescribeOrganizationConformancePackStatusesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeOrganizationConformancePackStatuses | str,
    open_enum_validator(XAmzTargetDescribeOrganizationConformancePackStatuses),
]
