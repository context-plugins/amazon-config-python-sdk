from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .status_detail_filters import StatusDetailFilters, StatusDetailFiltersDict


class GetOrganizationConfigRuleDetailedStatusRequest(SdkBaseModel):
    organization_config_rule_name: str = Field(alias="OrganizationConfigRuleName")
    """The name of your organization Config rule for which you want status details for member accounts."""

    filters: Optional[StatusDetailFilters] = Field(default=UNSET, alias="Filters")
    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of OrganizationConfigRuleDetailedStatus returned on each page. If you do not specify a number,
    Config uses the default. The default is 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class GetOrganizationConfigRuleDetailedStatusRequestDict(TypedDict):
    organization_config_rule_name: str
    filters: NotRequired[StatusDetailFiltersDict]
    limit: NotRequired[int]
    next_token: NotRequired[str]
