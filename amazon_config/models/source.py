from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_policy_details import CustomPolicyDetails, CustomPolicyDetailsDict
from .enums.owner import OwnerOrStr
from .source_detail import SourceDetail, SourceDetailDict


class Source(SdkBaseModel):
    owner: OwnerOrStr = Field(alias="Owner")
    """Indicates whether Amazon Web Services or the customer owns and manages the Config rule. Config Managed Rules are
    predefined rules owned by Amazon Web Services. For more information, see Config Managed Rules in the Config
    developer guide. Config Custom Rules are rules that you can develop either with Guard (CUSTOM_POLICY) or Lambda
    (CUSTOM_LAMBDA). For more information, see Config Custom Rules in the Config developer guide."""

    source_identifier: Optional[str] = Field(default=UNSET, alias="SourceIdentifier")
    """For Config Managed rules, a predefined identifier from a list. For example, IAM_PASSWORD_POLICY is a managed
    rule. To reference a managed rule, see List of Config Managed Rules. For Config Custom Lambda rules, the identifier
    is the Amazon Resource Name (ARN) of the rule's Lambda function, such as
    arn:aws:lambda:us-east-2:123456789012:function:custom_rule_name. For Config Custom Policy rules, this field will be
    ignored."""

    source_details: Optional[list[SourceDetail]] = Field(default=UNSET, alias="SourceDetails")
    """Provides the source and the message types that cause Config to evaluate your Amazon Web Services resources
    against a rule. It also provides the frequency with which you want Config to run evaluations for the rule if the
    trigger type is periodic. If the owner is set to CUSTOM_POLICY, the only acceptable values for the Config rule
    trigger message type are ConfigurationItemChangeNotification and OversizedConfigurationItemChangeNotification."""

    custom_policy_details: Optional[CustomPolicyDetails] = Field(default=UNSET, alias="CustomPolicyDetails")


class SourceDict(TypedDict):
    owner: OwnerOrStr
    source_identifier: NotRequired[str]
    source_details: NotRequired[list[SourceDetailDict]]
    custom_policy_details: NotRequired[CustomPolicyDetailsDict]
