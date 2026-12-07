from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.organization_rule_status import OrganizationRuleStatusOrStr


class OrganizationConfigRuleStatus(SdkBaseModel):
    organization_config_rule_name: str = Field(alias="OrganizationConfigRuleName")
    """The name that you assign to organization Config rule."""

    organization_rule_status: OrganizationRuleStatusOrStr = Field(alias="OrganizationRuleStatus")
    """Indicates deployment status of an organization Config rule. When management account calls
    PutOrganizationConfigRule action for the first time, Config rule status is created in all the member accounts. When
    management account calls PutOrganizationConfigRule action for the second time, Config rule status is updated in all
    the member accounts. Additionally, Config rule status is updated when one or more member accounts join or leave an
    organization. Config rule status is deleted when the management account deletes OrganizationConfigRule in all the
    member accounts and disables service access for c"""

    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """An error code that is returned when organization Config rule creation or deletion has failed."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """An error message indicating that organization Config rule creation or deletion failed due to an error."""

    last_update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateTime")
    """The timestamp of the last update."""


class OrganizationConfigRuleStatusDict(TypedDict):
    organization_config_rule_name: str
    organization_rule_status: OrganizationRuleStatusOrStr
    error_code: NotRequired[str]
    error_message: NotRequired[str]
    last_update_time: NotRequired[RFC3339DateTime]
