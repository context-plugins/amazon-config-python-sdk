from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregate_conformance_pack_compliance_count import (
    AggregateConformancePackComplianceCount,
    AggregateConformancePackComplianceCountDict,
)


class AggregateConformancePackComplianceSummary(SdkBaseModel):
    compliance_summary: Optional[AggregateConformancePackComplianceCount] = Field(
        default=UNSET, alias="ComplianceSummary"
    )
    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """Groups the result based on Amazon Web Services account ID or Amazon Web Services Region."""


class AggregateConformancePackComplianceSummaryDict(TypedDict):
    compliance_summary: NotRequired[AggregateConformancePackComplianceCountDict]
    group_name: NotRequired[str]
