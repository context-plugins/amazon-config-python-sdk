from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeRemediationConfigurationsRequest(SdkBaseModel):
    config_rule_names: list[str] = Field(alias="ConfigRuleNames")
    """A list of Config rule names of remediation configurations for which you want details."""


class DescribeRemediationConfigurationsRequestDict(TypedDict):
    config_rule_names: list[str]
