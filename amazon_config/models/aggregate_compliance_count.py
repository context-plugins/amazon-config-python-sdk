from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compliance_summary import ComplianceSummary, ComplianceSummaryDict


class AggregateComplianceCount(SdkBaseModel):
    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """The 12-digit account ID or region based on the GroupByKey value."""

    compliance_summary: Optional[ComplianceSummary] = Field(default=UNSET, alias="ComplianceSummary")


class AggregateComplianceCountDict(TypedDict):
    group_name: NotRequired[str]
    compliance_summary: NotRequired[ComplianceSummaryDict]
