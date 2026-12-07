from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compliance import Compliance, ComplianceDict


class ComplianceByConfigRule(SdkBaseModel):
    config_rule_name: Optional[str] = Field(default=UNSET, alias="ConfigRuleName")
    """The name of the Config rule."""

    compliance: Optional[Compliance] = Field(default=UNSET, alias="Compliance")


class ComplianceByConfigRuleDict(TypedDict):
    config_rule_name: NotRequired[str]
    compliance: NotRequired[ComplianceDict]
