from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compliance import Compliance, ComplianceDict


class AggregateComplianceByConfigRule(SdkBaseModel):
    config_rule_name: Optional[str] = Field(default=UNSET, alias="ConfigRuleName")
    """The name of the Config rule."""

    compliance: Optional[Compliance] = Field(default=UNSET, alias="Compliance")
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The 12-digit account ID of the source account."""

    aws_region: Optional[str] = Field(default=UNSET, alias="AwsRegion")
    """The source region from where the data is aggregated."""


class AggregateComplianceByConfigRuleDict(TypedDict):
    config_rule_name: NotRequired[str]
    compliance: NotRequired[ComplianceDict]
    account_id: NotRequired[str]
    aws_region: NotRequired[str]
