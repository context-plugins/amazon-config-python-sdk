from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeConfigRuleEvaluationStatusRequest(SdkBaseModel):
    config_rule_names: Optional[list[str]] = Field(default=UNSET, alias="ConfigRuleNames")
    """The name of the Config managed rules for which you want status information. If you do not specify any names,
    Config returns status information for all Config managed rules that you use."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The nextToken string returned on a previous page that you use to get the next page of results in a paginated
    response."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The number of rule evaluation results that you want returned. This parameter is required if the rule limit for
    your account is more than the default of 1000 rules. For information about requesting a rule limit increase, see
    Config Limits in the Amazon Web Services General Reference Guide."""


class DescribeConfigRuleEvaluationStatusRequestDict(TypedDict):
    config_rule_names: NotRequired[list[str]]
    next_token: NotRequired[str]
    limit: NotRequired[int]
