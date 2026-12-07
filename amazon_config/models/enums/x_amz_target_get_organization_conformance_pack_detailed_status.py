from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetOrganizationConformancePackDetailedStatus(str, Enum):
    STARLING_DOVE_SERVICE_GET_ORGANIZATION_CONFORMANCE_PACK_DETAILED_STATUS = "StarlingDoveService.GetOrganizationConformancePackDetailedStatus"

    __str__ = str.__str__


XAmzTargetGetOrganizationConformancePackDetailedStatusOrStr: TypeAlias = Annotated[
    XAmzTargetGetOrganizationConformancePackDetailedStatus | str,
    open_enum_validator(XAmzTargetGetOrganizationConformancePackDetailedStatus),
]
