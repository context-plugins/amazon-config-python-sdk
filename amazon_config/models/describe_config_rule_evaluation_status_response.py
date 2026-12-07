from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .config_rule_evaluation_status import ConfigRuleEvaluationStatus, ConfigRuleEvaluationStatusDict


class DescribeConfigRuleEvaluationStatusResponse(SdkBaseModel):
    config_rules_evaluation_status: Optional[list[ConfigRuleEvaluationStatus]] = Field(
        default=UNSET, alias="ConfigRulesEvaluationStatus"
    )
    """Status information about your Config managed rules."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The string that you use in a subsequent request to get the next page of results in a paginated response."""


class DescribeConfigRuleEvaluationStatusResponseDict(TypedDict):
    config_rules_evaluation_status: NotRequired[list[ConfigRuleEvaluationStatusDict]]
    next_token: NotRequired[str]
