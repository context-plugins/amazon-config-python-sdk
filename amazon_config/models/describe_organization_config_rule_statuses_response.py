from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .organization_config_rule_status import OrganizationConfigRuleStatus, OrganizationConfigRuleStatusDict


class DescribeOrganizationConfigRuleStatusesResponse(SdkBaseModel):
    organization_config_rule_statuses: Optional[list[OrganizationConfigRuleStatus]] = Field(
        default=UNSET, alias="OrganizationConfigRuleStatuses"
    )
    """A list of OrganizationConfigRuleStatus objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class DescribeOrganizationConfigRuleStatusesResponseDict(TypedDict):
    organization_config_rule_statuses: NotRequired[list[OrganizationConfigRuleStatusDict]]
    next_token: NotRequired[str]
