from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.maximum_execution_frequency_organization_custom_rule_metadata import (
    MaximumExecutionFrequencyOrganizationCustomRuleMetadataOrStr,
)
from .enums.organization_config_rule_trigger_type import OrganizationConfigRuleTriggerTypeOrStr


class OrganizationCustomRuleMetadata(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description that you provide for your organization Config rule."""

    lambda_function_arn: str = Field(alias="LambdaFunctionArn")
    """The lambda function ARN."""

    organization_config_rule_trigger_types: list[OrganizationConfigRuleTriggerTypeOrStr] = Field(
        alias="OrganizationConfigRuleTriggerTypes"
    )
    """The type of notification that triggers Config to run an evaluation for a rule. You can specify the following
    notification types: ConfigurationItemChangeNotification - Triggers an evaluation when Config delivers a
    configuration item as a result of a resource change. OversizedConfigurationItemChangeNotification - Triggers an
    evaluation when Config delivers an oversized configuration item. Config may generate this notification type when a
    resource changes and the notification exceeds the maximum size allowed by Amazon SNS. ScheduledNotification -
    Triggers a periodic evaluation at the frequency sp"""

    input_parameters: Optional[str] = Field(default=UNSET, alias="InputParameters")
    """A string, in JSON format, that is passed to your organization Config rule Lambda function."""

    maximum_execution_frequency: Optional[MaximumExecutionFrequencyOrganizationCustomRuleMetadataOrStr] = Field(
        default=UNSET, alias="MaximumExecutionFrequency"
    )
    """The maximum frequency with which Config runs evaluations for a rule. Your custom rule is triggered when Config
    delivers the configuration snapshot. For more information, see ConfigSnapshotDeliveryProperties. By default, rules
    with a periodic trigger are evaluated every 24 hours. To change the frequency, specify a valid value for the
    MaximumExecutionFrequency parameter."""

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


class OrganizationCustomRuleMetadataDict(TypedDict):
    description: NotRequired[str]
    lambda_function_arn: str
    organization_config_rule_trigger_types: list[OrganizationConfigRuleTriggerTypeOrStr]
    input_parameters: NotRequired[str]
    maximum_execution_frequency: NotRequired[MaximumExecutionFrequencyOrganizationCustomRuleMetadataOrStr]
    resource_types_scope: NotRequired[list[str]]
    resource_id_scope: NotRequired[str]
    tag_key_scope: NotRequired[str]
    tag_value_scope: NotRequired[str]
