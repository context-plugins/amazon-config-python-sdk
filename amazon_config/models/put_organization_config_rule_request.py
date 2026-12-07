from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .organization_custom_policy_rule_metadata import (
    OrganizationCustomPolicyRuleMetadata,
    OrganizationCustomPolicyRuleMetadataDict,
)
from .organization_custom_rule_metadata import OrganizationCustomRuleMetadata, OrganizationCustomRuleMetadataDict
from .organization_managed_rule_metadata import OrganizationManagedRuleMetadata, OrganizationManagedRuleMetadataDict
from .tag_model import TagModel, TagModelDict


class PutOrganizationConfigRuleRequest(SdkBaseModel):
    organization_config_rule_name: str = Field(alias="OrganizationConfigRuleName")
    """The name that you assign to an organization Config rule."""

    organization_managed_rule_metadata: Optional[OrganizationManagedRuleMetadata] = Field(
        default=UNSET, alias="OrganizationManagedRuleMetadata"
    )
    organization_custom_rule_metadata: Optional[OrganizationCustomRuleMetadata] = Field(
        default=UNSET, alias="OrganizationCustomRuleMetadata"
    )
    excluded_accounts: Optional[list[str]] = Field(default=UNSET, alias="ExcludedAccounts")
    """A comma-separated list of accounts that you want to exclude from an organization Config rule."""

    organization_custom_policy_rule_metadata: Optional[OrganizationCustomPolicyRuleMetadata] = Field(
        default=UNSET, alias="OrganizationCustomPolicyRuleMetadata"
    )
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the organization Config rule. Each tag consists of a key and an optional value, both of which you
    define."""


class PutOrganizationConfigRuleRequestDict(TypedDict):
    organization_config_rule_name: str
    organization_managed_rule_metadata: NotRequired[OrganizationManagedRuleMetadataDict]
    organization_custom_rule_metadata: NotRequired[OrganizationCustomRuleMetadataDict]
    excluded_accounts: NotRequired[list[str]]
    organization_custom_policy_rule_metadata: NotRequired[OrganizationCustomPolicyRuleMetadataDict]
    tags: NotRequired[list[TagModelDict]]
