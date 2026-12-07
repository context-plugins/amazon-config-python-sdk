from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.member_account_rule_status import MemberAccountRuleStatusOrStr


class StatusDetailFilters(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The 12-digit account ID of the member account within an organization."""

    member_account_rule_status: Optional[MemberAccountRuleStatusOrStr] = Field(
        default=UNSET, alias="MemberAccountRuleStatus"
    )
    """Indicates deployment status for Config rule in the member account. When management account calls
    PutOrganizationConfigRule action for the first time, Config rule status is created in the member account. When
    management account calls PutOrganizationConfigRule action for the second time, Config rule status is updated in the
    member account. Config rule status is deleted when the management account deletes OrganizationConfigRule and
    disables service access for config-multiaccountsetup.amazonaws.com. Config sets the state of the rule to:
    CREATE_SUCCESSFUL when Config rule has been created in the me"""


class StatusDetailFiltersDict(TypedDict):
    account_id: NotRequired[str]
    member_account_rule_status: NotRequired[MemberAccountRuleStatusOrStr]
