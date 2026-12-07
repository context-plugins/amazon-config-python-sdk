from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteOrganizationConformancePack(str, Enum):
    STARLING_DOVE_SERVICE_DELETE_ORGANIZATION_CONFORMANCE_PACK = "StarlingDoveService.DeleteOrganizationConformancePack"

    __str__ = str.__str__


XAmzTargetDeleteOrganizationConformancePackOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteOrganizationConformancePack | str, open_enum_validator(XAmzTargetDeleteOrganizationConformancePack)
]
