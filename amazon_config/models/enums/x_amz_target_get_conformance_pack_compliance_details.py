from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetConformancePackComplianceDetails(str, Enum):
    STARLING_DOVE_SERVICE_GET_CONFORMANCE_PACK_COMPLIANCE_DETAILS = "StarlingDoveService.GetConformancePackComplianceDetails"

    __str__ = str.__str__


XAmzTargetGetConformancePackComplianceDetailsOrStr: TypeAlias = Annotated[
    XAmzTargetGetConformancePackComplianceDetails | str,
    open_enum_validator(XAmzTargetGetConformancePackComplianceDetails),
]
