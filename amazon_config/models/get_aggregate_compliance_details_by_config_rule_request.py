from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.compliance_type_get_aggregate_compliance_details_by_config_rule_request import (
    ComplianceTypeGetAggregateComplianceDetailsByConfigRuleRequestOrStr,
)


class GetAggregateComplianceDetailsByConfigRuleRequest(SdkBaseModel):
    configuration_aggregator_name: str = Field(alias="ConfigurationAggregatorName")
    """The name of the configuration aggregator."""

    config_rule_name: str = Field(alias="ConfigRuleName")
    """The name of the Config rule for which you want compliance information."""

    account_id: str = Field(alias="AccountId")
    """The 12-digit account ID of the source account."""

    aws_region: str = Field(alias="AwsRegion")
    """The source region from where the data is aggregated."""

    compliance_type: Optional[ComplianceTypeGetAggregateComplianceDetailsByConfigRuleRequestOrStr] = Field(
        default=UNSET, alias="ComplianceType"
    )
    """The resource compliance status. For the GetAggregateComplianceDetailsByConfigRuleRequest data type, Config
    supports only the COMPLIANT and NON_COMPLIANT. Config does not support the NOT_APPLICABLE and INSUFFICIENT_DATA
    values."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of evaluation results returned on each page. The default is 50. You cannot specify a number
    greater than 100. If you specify 0, Config uses the default."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class GetAggregateComplianceDetailsByConfigRuleRequestDict(TypedDict):
    configuration_aggregator_name: str
    config_rule_name: str
    account_id: str
    aws_region: str
    compliance_type: NotRequired[ComplianceTypeGetAggregateComplianceDetailsByConfigRuleRequestOrStr]
    limit: NotRequired[int]
    next_token: NotRequired[str]
