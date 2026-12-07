from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeOrganizationConfigRuleStatusesRequest(SdkBaseModel):
    organization_config_rule_names: Optional[list[str]] = Field(default=UNSET, alias="OrganizationConfigRuleNames")
    """The names of organization Config rules for which you want status details. If you do not specify any names, Config
    returns details for all your organization Config rules."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of OrganizationConfigRuleStatuses returned on each page. If you do no specify a number, Config
    uses the default. The default is 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class DescribeOrganizationConfigRuleStatusesRequestDict(TypedDict):
    organization_config_rule_names: NotRequired[list[str]]
    limit: NotRequired[int]
    next_token: NotRequired[str]
