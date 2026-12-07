from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetComplianceSummaryByResourceType(str, Enum):
    STARLING_DOVE_SERVICE_GET_COMPLIANCE_SUMMARY_BY_RESOURCE_TYPE = "StarlingDoveService.GetComplianceSummaryByResourceType"

    __str__ = str.__str__


XAmzTargetGetComplianceSummaryByResourceTypeOrStr: TypeAlias = Annotated[
    XAmzTargetGetComplianceSummaryByResourceType | str,
    open_enum_validator(XAmzTargetGetComplianceSummaryByResourceType),
]
