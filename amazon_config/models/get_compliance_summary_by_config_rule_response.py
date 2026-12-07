from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compliance_summary import ComplianceSummary, ComplianceSummaryDict


class GetComplianceSummaryByConfigRuleResponse(SdkBaseModel):
    compliance_summary: Optional[ComplianceSummary] = Field(default=UNSET, alias="ComplianceSummary")


class GetComplianceSummaryByConfigRuleResponseDict(TypedDict):
    compliance_summary: NotRequired[ComplianceSummaryDict]
