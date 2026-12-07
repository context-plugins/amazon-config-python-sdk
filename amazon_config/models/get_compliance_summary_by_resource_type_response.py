from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compliance_summary_by_resource_type import ComplianceSummaryByResourceType, ComplianceSummaryByResourceTypeDict


class GetComplianceSummaryByResourceTypeResponse(SdkBaseModel):
    compliance_summaries_by_resource_type: Optional[list[ComplianceSummaryByResourceType]] = Field(
        default=UNSET, alias="ComplianceSummariesByResourceType"
    )
    """The number of resources that are compliant and the number that are noncompliant. If one or more resource types
    were provided with the request, the numbers are returned for each resource type. The maximum number returned is
    100."""


class GetComplianceSummaryByResourceTypeResponseDict(TypedDict):
    compliance_summaries_by_resource_type: NotRequired[list[ComplianceSummaryByResourceTypeDict]]
