from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregate_compliance_by_config_rule import AggregateComplianceByConfigRule, AggregateComplianceByConfigRuleDict


class DescribeAggregateComplianceByConfigRulesResponse(SdkBaseModel):
    aggregate_compliance_by_config_rules: Optional[list[AggregateComplianceByConfigRule]] = Field(
        default=UNSET, alias="AggregateComplianceByConfigRules"
    )
    """Returns a list of AggregateComplianceByConfigRule object."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class DescribeAggregateComplianceByConfigRulesResponseDict(TypedDict):
    aggregate_compliance_by_config_rules: NotRequired[list[AggregateComplianceByConfigRuleDict]]
    next_token: NotRequired[str]
