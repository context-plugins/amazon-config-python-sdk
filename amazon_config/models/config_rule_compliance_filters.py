from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.compliance_type_config_rule_compliance_filters import ComplianceTypeConfigRuleComplianceFiltersOrStr


class ConfigRuleComplianceFilters(SdkBaseModel):
    config_rule_name: Optional[str] = Field(default=UNSET, alias="ConfigRuleName")
    """The name of the Config rule."""

    compliance_type: Optional[ComplianceTypeConfigRuleComplianceFiltersOrStr] = Field(
        default=UNSET, alias="ComplianceType"
    )
    """The rule compliance status. For the ConfigRuleComplianceFilters data type, Config supports only COMPLIANT and
    NON_COMPLIANT. Config does not support the NOT_APPLICABLE and the INSUFFICIENT_DATA values."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The 12-digit account ID of the source account."""

    aws_region: Optional[str] = Field(default=UNSET, alias="AwsRegion")
    """The source region where the data is aggregated."""


class ConfigRuleComplianceFiltersDict(TypedDict):
    config_rule_name: NotRequired[str]
    compliance_type: NotRequired[ComplianceTypeConfigRuleComplianceFiltersOrStr]
    account_id: NotRequired[str]
    aws_region: NotRequired[str]
