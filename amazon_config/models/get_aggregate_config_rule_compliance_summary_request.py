from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .config_rule_compliance_summary_filters import (
    ConfigRuleComplianceSummaryFilters,
    ConfigRuleComplianceSummaryFiltersDict,
)
from .enums.group_by_key import GroupByKeyOrStr


class GetAggregateConfigRuleComplianceSummaryRequest(SdkBaseModel):
    configuration_aggregator_name: str = Field(alias="ConfigurationAggregatorName")
    """The name of the configuration aggregator."""

    filters: Optional[ConfigRuleComplianceSummaryFilters] = Field(default=UNSET, alias="Filters")
    group_by_key: Optional[GroupByKeyOrStr] = Field(default=UNSET, alias="GroupByKey")
    """Groups the result based on ACCOUNT_ID or AWS_REGION."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of evaluation results returned on each page. The default is 1000. You cannot specify a number
    greater than 1000. If you specify 0, Config uses the default."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class GetAggregateConfigRuleComplianceSummaryRequestDict(TypedDict):
    configuration_aggregator_name: str
    filters: NotRequired[ConfigRuleComplianceSummaryFiltersDict]
    group_by_key: NotRequired[GroupByKeyOrStr]
    limit: NotRequired[int]
    next_token: NotRequired[str]
