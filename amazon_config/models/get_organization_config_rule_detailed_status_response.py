from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .member_account_status import MemberAccountStatus, MemberAccountStatusDict


class GetOrganizationConfigRuleDetailedStatusResponse(SdkBaseModel):
    organization_config_rule_detailed_status: Optional[list[MemberAccountStatus]] = Field(
        default=UNSET, alias="OrganizationConfigRuleDetailedStatus"
    )
    """A list of MemberAccountStatus objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""


class GetOrganizationConfigRuleDetailedStatusResponseDict(TypedDict):
    organization_config_rule_detailed_status: NotRequired[list[MemberAccountStatusDict]]
    next_token: NotRequired[str]
