from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .compliance_contributor_count import ComplianceContributorCount, ComplianceContributorCountDict


class ComplianceSummary(SdkBaseModel):
    compliant_resource_count: Optional[ComplianceContributorCount] = Field(
        default=UNSET, alias="CompliantResourceCount"
    )
    non_compliant_resource_count: Optional[ComplianceContributorCount] = Field(
        default=UNSET, alias="NonCompliantResourceCount"
    )
    compliance_summary_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ComplianceSummaryTimestamp")
    """The time that Config created the compliance summary."""


class ComplianceSummaryDict(TypedDict):
    compliant_resource_count: NotRequired[ComplianceContributorCountDict]
    non_compliant_resource_count: NotRequired[ComplianceContributorCountDict]
    compliance_summary_timestamp: NotRequired[RFC3339DateTime]
