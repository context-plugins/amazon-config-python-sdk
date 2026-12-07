from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.maximum_execution_frequency_variant_lqarmd import MaximumExecutionFrequencyVariantLqarmdOrStr
from .enums.organization_config_rule_trigger_type_without_scheduled_notification import (
    OrganizationConfigRuleTriggerTypeWithoutScheduledNotificationOrStr,
)


class OrganizationCustomPolicyRuleMetadata(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description that you provide for your organization Config Custom Policy rule."""

    organization_config_rule_trigger_types: Optional[
        list[OrganizationConfigRuleTriggerTypeWithoutScheduledNotificationOrStr]
    ] = Field(default=UNSET, alias="OrganizationConfigRuleTriggerTypes")
    """The type of notification that initiates Config to run an evaluation for a rule. For Config Custom Policy rules,
    Config supports change-initiated notification types: ConfigurationItemChangeNotification - Initiates an evaluation
    when Config delivers a configuration item as a result of a resource change.
    OversizedConfigurationItemChangeNotification - Initiates an evaluation when Config delivers an oversized
    configuration item. Config may generate this notification type when a resource changes and the notification exceeds
    the maximum size allowed by Amazon SNS."""

    input_parameters: Optional[str] = Field(default=UNSET, alias="InputParameters")
    """A string, in JSON format, that is passed to your organization Config Custom Policy rule."""

    maximum_execution_frequency: Optional[MaximumExecutionFrequencyVariantLqarmdOrStr] = Field(
        default=UNSET, alias="MaximumExecutionFrequency"
    )
    """The maximum frequency with which Config runs evaluations for a rule. Your Config Custom Policy rule is triggered
    when Config delivers the configuration snapshot. For more information, see ConfigSnapshotDeliveryProperties."""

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

    policy_runtime: str = Field(alias="PolicyRuntime")
    """The runtime system for your organization Config Custom Policy rules. Guard is a policy-as-code language that
    allows you to write policies that are enforced by Config Custom Policy rules. For more information about Guard, see
    the Guard GitHub Repository."""

    policy_text: str = Field(alias="PolicyText")
    """The policy definition containing the logic for your organization Config Custom Policy rule."""

    debug_log_delivery_accounts: Optional[list[str]] = Field(default=UNSET, alias="DebugLogDeliveryAccounts")
    """A list of accounts that you can enable debug logging for your organization Config Custom Policy rule. List is
    null when debug logging is enabled for all accounts."""


class OrganizationCustomPolicyRuleMetadataDict(TypedDict):
    description: NotRequired[str]
    organization_config_rule_trigger_types: NotRequired[
        list[OrganizationConfigRuleTriggerTypeWithoutScheduledNotificationOrStr]
    ]
    input_parameters: NotRequired[str]
    maximum_execution_frequency: NotRequired[MaximumExecutionFrequencyVariantLqarmdOrStr]
    resource_types_scope: NotRequired[list[str]]
    resource_id_scope: NotRequired[str]
    tag_key_scope: NotRequired[str]
    tag_value_scope: NotRequired[str]
    policy_runtime: str
    policy_text: str
    debug_log_delivery_accounts: NotRequired[list[str]]
