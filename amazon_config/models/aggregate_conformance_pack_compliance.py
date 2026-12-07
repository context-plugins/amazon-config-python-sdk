from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.compliance_type_without_notapplicable import ComplianceTypeWithoutNotapplicableOrStr


class AggregateConformancePackCompliance(SdkBaseModel):
    compliance_type: Optional[ComplianceTypeWithoutNotapplicableOrStr] = Field(default=UNSET, alias="ComplianceType")
    """The compliance status of the conformance pack."""

    compliant_rule_count: Optional[int] = Field(default=UNSET, alias="CompliantRuleCount")
    """The number of compliant Config Rules."""

    non_compliant_rule_count: Optional[int] = Field(default=UNSET, alias="NonCompliantRuleCount")
    """The number of noncompliant Config Rules."""

    total_rule_count: Optional[int] = Field(default=UNSET, alias="TotalRuleCount")
    """Total number of compliant rules, noncompliant rules, and the rules that do not have any applicable resources to
    evaluate upon resulting in insufficient data."""


class AggregateConformancePackComplianceDict(TypedDict):
    compliance_type: NotRequired[ComplianceTypeWithoutNotapplicableOrStr]
    compliant_rule_count: NotRequired[int]
    non_compliant_rule_count: NotRequired[int]
    total_rule_count: NotRequired[int]
