from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .describe_config_rules_filters import DescribeConfigRulesFilters, DescribeConfigRulesFiltersDict


class DescribeConfigRulesRequest(SdkBaseModel):
    config_rule_names: Optional[list[str]] = Field(default=UNSET, alias="ConfigRuleNames")
    """The names of the Config rules for which you want details. If you do not specify any names, Config returns details
    for all your rules."""

    filters: Optional[DescribeConfigRulesFilters] = Field(default=UNSET, alias="Filters")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class DescribeConfigRulesRequestDict(TypedDict):
    config_rule_names: NotRequired[list[str]]
    filters: NotRequired[DescribeConfigRulesFiltersDict]
    next_token: NotRequired[str]
