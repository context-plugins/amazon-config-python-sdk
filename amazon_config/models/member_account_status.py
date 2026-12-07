from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.member_account_rule_status import MemberAccountRuleStatusOrStr


class MemberAccountStatus(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    """The 12-digit account ID of a member account."""

    config_rule_name: str = Field(alias="ConfigRuleName")
    """The name of Config rule deployed in the member account."""

    member_account_rule_status: MemberAccountRuleStatusOrStr = Field(alias="MemberAccountRuleStatus")
    """Indicates deployment status for Config rule in the member account. When management account calls
    PutOrganizationConfigRule action for the first time, Config rule status is created in the member account. When
    management account calls PutOrganizationConfigRule action for the second time, Config rule status is updated in the
    member account. Config rule status is deleted when the management account deletes OrganizationConfigRule and
    disables service access for config-multiaccountsetup.amazonaws.com. Config sets the state of the rule to:
    CREATE_SUCCESSFUL when Config rule has been created in the me"""

    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """An error code that is returned when Config rule creation or deletion failed in the member account."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """An error message indicating that Config rule account creation or deletion has failed due to an error in the
    member account."""

    last_update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateTime")
    """The timestamp of the last status update."""


class MemberAccountStatusDict(TypedDict):
    account_id: str
    config_rule_name: str
    member_account_rule_status: MemberAccountRuleStatusOrStr
    error_code: NotRequired[str]
    error_message: NotRequired[str]
    last_update_time: NotRequired[RFC3339DateTime]
