from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAggregateConformancePackComplianceSummary(str, Enum):
    STARLING_DOVE_SERVICE_GET_AGGREGATE_CONFORMANCE_PACK_COMPLIANCE_SUMMARY = "StarlingDoveService.GetAggregateConformancePackComplianceSummary"

    __str__ = str.__str__


XAmzTargetGetAggregateConformancePackComplianceSummaryOrStr: TypeAlias = Annotated[
    XAmzTargetGetAggregateConformancePackComplianceSummary | str,
    open_enum_validator(XAmzTargetGetAggregateConformancePackComplianceSummary),
]
