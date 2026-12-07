from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .config_rule import ConfigRule, ConfigRuleDict


class DescribeConfigRulesResponse(SdkBaseModel):
    config_rules: Optional[list[ConfigRule]] = Field(default=UNSET, alias="ConfigRules")
    """The details about your Config rules."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The string that you use in a subsequent request to get the next page of results in a paginated response."""


class DescribeConfigRulesResponseDict(TypedDict):
    config_rules: NotRequired[list[ConfigRuleDict]]
    next_token: NotRequired[str]
