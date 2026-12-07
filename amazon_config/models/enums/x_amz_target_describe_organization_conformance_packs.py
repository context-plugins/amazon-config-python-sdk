from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeOrganizationConformancePacks(str, Enum):
    STARLING_DOVE_SERVICE_DESCRIBE_ORGANIZATION_CONFORMANCE_PACKS = "StarlingDoveService.DescribeOrganizationConformancePacks"

    __str__ = str.__str__


XAmzTargetDescribeOrganizationConformancePacksOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeOrganizationConformancePacks | str,
    open_enum_validator(XAmzTargetDescribeOrganizationConformancePacks),
]
