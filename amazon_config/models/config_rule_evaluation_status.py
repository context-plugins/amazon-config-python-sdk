from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ConfigRuleEvaluationStatus(SdkBaseModel):
    config_rule_name: Optional[str] = Field(default=UNSET, alias="ConfigRuleName")
    """The name of the Config rule."""

    config_rule_arn: Optional[str] = Field(default=UNSET, alias="ConfigRuleArn")
    """The Amazon Resource Name (ARN) of the Config rule."""

    config_rule_id: Optional[str] = Field(default=UNSET, alias="ConfigRuleId")
    """The ID of the Config rule."""

    last_successful_invocation_time: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="LastSuccessfulInvocationTime"
    )
    """The time that Config last successfully invoked the Config rule to evaluate your Amazon Web Services resources."""

    last_failed_invocation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastFailedInvocationTime")
    """The time that Config last failed to invoke the Config rule to evaluate your Amazon Web Services resources."""

    last_successful_evaluation_time: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="LastSuccessfulEvaluationTime"
    )
    """The time that Config last successfully evaluated your Amazon Web Services resources against the rule."""

    last_failed_evaluation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastFailedEvaluationTime")
    """The time that Config last failed to evaluate your Amazon Web Services resources against the rule."""

    first_activated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="FirstActivatedTime")
    """The time that you first activated the Config rule."""

    last_deactivated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastDeactivatedTime")
    """The time that you last turned off the Config rule."""

    last_error_code: Optional[str] = Field(default=UNSET, alias="LastErrorCode")
    """The error code that Config returned when the rule last failed."""

    last_error_message: Optional[str] = Field(default=UNSET, alias="LastErrorMessage")
    """The error message that Config returned when the rule last failed."""

    first_evaluation_started: Optional[bool] = Field(default=UNSET, alias="FirstEvaluationStarted")
    """Indicates whether Config has evaluated your resources against the rule at least once. true - Config has evaluated
    your Amazon Web Services resources against the rule at least once. false - Config has not finished evaluating your
    Amazon Web Services resources against the rule at least once."""

    last_debug_log_delivery_status: Optional[str] = Field(default=UNSET, alias="LastDebugLogDeliveryStatus")
    """The status of the last attempted delivery of a debug log for your Config Custom Policy rules. Either Successful
    or Failed."""

    last_debug_log_delivery_status_reason: Optional[str] = Field(
        default=UNSET, alias="LastDebugLogDeliveryStatusReason"
    )
    """The reason Config was not able to deliver a debug log. This is for the last failed attempt to retrieve a debug
    log for your Config Custom Policy rules."""

    last_debug_log_delivery_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastDebugLogDeliveryTime")
    """The time Config last attempted to deliver a debug log for your Config Custom Policy rules."""


class ConfigRuleEvaluationStatusDict(TypedDict):
    config_rule_name: NotRequired[str]
    config_rule_arn: NotRequired[str]
    config_rule_id: NotRequired[str]
    last_successful_invocation_time: NotRequired[RFC3339DateTime]
    last_failed_invocation_time: NotRequired[RFC3339DateTime]
    last_successful_evaluation_time: NotRequired[RFC3339DateTime]
    last_failed_evaluation_time: NotRequired[RFC3339DateTime]
    first_activated_time: NotRequired[RFC3339DateTime]
    last_deactivated_time: NotRequired[RFC3339DateTime]
    last_error_code: NotRequired[str]
    last_error_message: NotRequired[str]
    first_evaluation_started: NotRequired[bool]
    last_debug_log_delivery_status: NotRequired[str]
    last_debug_log_delivery_status_reason: NotRequired[str]
    last_debug_log_delivery_time: NotRequired[RFC3339DateTime]
