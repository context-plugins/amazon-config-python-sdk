from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetConformancePackComplianceSummary(str, Enum):
    STARLING_DOVE_SERVICE_GET_CONFORMANCE_PACK_COMPLIANCE_SUMMARY = "StarlingDoveService.GetConformancePackComplianceSummary"

    __str__ = str.__str__


XAmzTargetGetConformancePackComplianceSummaryOrStr: TypeAlias = Annotated[
    XAmzTargetGetConformancePackComplianceSummary | str,
    open_enum_validator(XAmzTargetGetConformancePackComplianceSummary),
]
