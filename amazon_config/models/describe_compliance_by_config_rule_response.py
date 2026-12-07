from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compliance_by_config_rule import ComplianceByConfigRule, ComplianceByConfigRuleDict


class DescribeComplianceByConfigRuleResponse(SdkBaseModel):
    compliance_by_config_rules: Optional[list[ComplianceByConfigRule]] = Field(
        default=UNSET, alias="ComplianceByConfigRules"
    )
    """Indicates whether each of the specified Config rules is compliant."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The string that you use in a subsequent request to get the next page of results in a paginated response."""


class DescribeComplianceByConfigRuleResponseDict(TypedDict):
    compliance_by_config_rules: NotRequired[list[ComplianceByConfigRuleDict]]
    next_token: NotRequired[str]
