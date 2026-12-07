from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutOrganizationConformancePack(str, Enum):
    STARLING_DOVE_SERVICE_PUT_ORGANIZATION_CONFORMANCE_PACK = "StarlingDoveService.PutOrganizationConformancePack"

    __str__ = str.__str__


XAmzTargetPutOrganizationConformancePackOrStr: TypeAlias = Annotated[
    XAmzTargetPutOrganizationConformancePack | str, open_enum_validator(XAmzTargetPutOrganizationConformancePack)
]
