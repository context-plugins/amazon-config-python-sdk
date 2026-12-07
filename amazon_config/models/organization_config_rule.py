from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .organization_custom_policy_rule_metadata_no_policy import (
    OrganizationCustomPolicyRuleMetadataNoPolicy,
    OrganizationCustomPolicyRuleMetadataNoPolicyDict,
)
from .organization_custom_rule_metadata import OrganizationCustomRuleMetadata, OrganizationCustomRuleMetadataDict
from .organization_managed_rule_metadata import OrganizationManagedRuleMetadata, OrganizationManagedRuleMetadataDict


class OrganizationConfigRule(SdkBaseModel):
    organization_config_rule_name: str = Field(alias="OrganizationConfigRuleName")
    """The name that you assign to organization Config rule."""

    organization_config_rule_arn: str = Field(alias="OrganizationConfigRuleArn")
    """Amazon Resource Name (ARN) of organization Config rule."""

    organization_managed_rule_metadata: Optional[OrganizationManagedRuleMetadata] = Field(
        default=UNSET, alias="OrganizationManagedRuleMetadata"
    )
    organization_custom_rule_metadata: Optional[OrganizationCustomRuleMetadata] = Field(
        default=UNSET, alias="OrganizationCustomRuleMetadata"
    )
    excluded_accounts: Optional[list[str]] = Field(default=UNSET, alias="ExcludedAccounts")
    """A comma-separated list of accounts excluded from organization Config rule."""

    last_update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateTime")
    """The timestamp of the last update."""

    organization_custom_policy_rule_metadata: Optional[OrganizationCustomPolicyRuleMetadataNoPolicy] = Field(
        default=UNSET, alias="OrganizationCustomPolicyRuleMetadata"
    )


class OrganizationConfigRuleDict(TypedDict):
    organization_config_rule_name: str
    organization_config_rule_arn: str
    organization_managed_rule_metadata: NotRequired[OrganizationManagedRuleMetadataDict]
    organization_custom_rule_metadata: NotRequired[OrganizationCustomRuleMetadataDict]
    excluded_accounts: NotRequired[list[str]]
    last_update_time: NotRequired[RFC3339DateTime]
    organization_custom_policy_rule_metadata: NotRequired[OrganizationCustomPolicyRuleMetadataNoPolicyDict]
