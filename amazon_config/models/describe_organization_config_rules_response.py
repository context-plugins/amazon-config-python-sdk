from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .organization_config_rule import OrganizationConfigRule, OrganizationConfigRuleDict


class DescribeOrganizationConfigRulesResponse(SdkBaseModel):
    organization_config_rules: Optional[list[OrganizationConfigRule]] = Field(
        default=UNSET, alias="OrganizationConfigRules"
    )
    """Returns a list of OrganizationConfigRule objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class DescribeOrganizationConfigRulesResponseDict(TypedDict):
    organization_config_rules: NotRequired[list[OrganizationConfigRuleDict]]
    next_token: NotRequired[str]
