from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.maximum_execution_frequency_organization_managed_rule_metadata import (
    MaximumExecutionFrequencyOrganizationManagedRuleMetadataOrStr,
)


class OrganizationManagedRuleMetadata(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description that you provide for your organization Config rule."""

    rule_identifier: str = Field(alias="RuleIdentifier")
    """For organization config managed rules, a predefined identifier from a list. For example, IAM_PASSWORD_POLICY is a
    managed rule. To reference a managed rule, see Using Config managed rules."""

    input_parameters: Optional[str] = Field(default=UNSET, alias="InputParameters")
    """A string, in JSON format, that is passed to your organization Config rule Lambda function."""

    maximum_execution_frequency: Optional[MaximumExecutionFrequencyOrganizationManagedRuleMetadataOrStr] = Field(
        default=UNSET, alias="MaximumExecutionFrequency"
    )
    """The maximum frequency with which Config runs evaluations for a rule. This is for an Config managed rule that is
    triggered at a periodic frequency. By default, rules with a periodic trigger are evaluated every 24 hours. To change
    the frequency, specify a valid value for the MaximumExecutionFrequency parameter."""

    resource_types_scope: Optional[list[str]] = Field(default=UNSET, alias="ResourceTypesScope")
    """The type of the Amazon Web Services resource that was evaluated."""

    resource_id_scope: Optional[str] = Field(default=UNSET, alias="ResourceIdScope")
    """The ID of the Amazon Web Services resource that was evaluated."""

    tag_key_scope: Optional[str] = Field(default=UNSET, alias="TagKeyScope")
    """One part of a key-value pair that make up a tag. A key is a general label that acts like a category for more
    specific tag values."""

    tag_value_scope: Optional[str] = Field(default=UNSET, alias="TagValueScope")
    """The optional part of a key-value pair that make up a tag. A value acts as a descriptor within a tag category
    (key)."""


class OrganizationManagedRuleMetadataDict(TypedDict):
    description: NotRequired[str]
    rule_identifier: str
    input_parameters: NotRequired[str]
    maximum_execution_frequency: NotRequired[MaximumExecutionFrequencyOrganizationManagedRuleMetadataOrStr]
    resource_types_scope: NotRequired[list[str]]
    resource_id_scope: NotRequired[str]
    tag_key_scope: NotRequired[str]
    tag_value_scope: NotRequired[str]
