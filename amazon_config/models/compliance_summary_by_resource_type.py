from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compliance_summary import ComplianceSummary, ComplianceSummaryDict


class ComplianceSummaryByResourceType(SdkBaseModel):
    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The type of Amazon Web Services resource."""

    compliance_summary: Optional[ComplianceSummary] = Field(default=UNSET, alias="ComplianceSummary")


class ComplianceSummaryByResourceTypeDict(TypedDict):
    resource_type: NotRequired[str]
    compliance_summary: NotRequired[ComplianceSummaryDict]
