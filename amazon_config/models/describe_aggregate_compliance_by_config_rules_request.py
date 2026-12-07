from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .config_rule_compliance_filters import ConfigRuleComplianceFilters, ConfigRuleComplianceFiltersDict


class DescribeAggregateComplianceByConfigRulesRequest(SdkBaseModel):
    configuration_aggregator_name: str = Field(alias="ConfigurationAggregatorName")
    """The name of the configuration aggregator."""

    filters: Optional[ConfigRuleComplianceFilters] = Field(default=UNSET, alias="Filters")
    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of evaluation results returned on each page. The default is maximum. If you specify 0, Config
    uses the default."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class DescribeAggregateComplianceByConfigRulesRequestDict(TypedDict):
    configuration_aggregator_name: str
    filters: NotRequired[ConfigRuleComplianceFiltersDict]
    limit: NotRequired[int]
    next_token: NotRequired[str]
